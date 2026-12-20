import os
import uuid
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from backend.voice import text_to_urdu_audio
from backend.advice import get_advice_urdu

try:
    from backend.severity import estimate_severity
except Exception:
    estimate_severity = None
try:
    from backend.classifier import predict_crop
except Exception:
    predict_crop = None
try:
    from rag.advisor import generate_advice_urdu, sources_for
except Exception:
    generate_advice_urdu = None
    sources_for = None

CONF_MIN = 0.70
AUDIO_DIR = "audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

app = FastAPI(title="CropCare AI")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

LEVEL_UR = {"Mild": "ہلکی", "Moderate": "درمیانی", "Severe": "شدید", "Unknown": "نامعلوم"}
ALLOWED_CROPS = {"wheat", "sugarcane"}
DEMO_USER = {"email": "test@cropcare.com", "password": "Test1234", "name": "Demo Farmer"}


class LoginRequest(BaseModel):
    email: str
    password: str


def run_pipeline(crop, image_bytes):
    pct, level = 0.0, "Unknown"
    if estimate_severity:
        pct, level = estimate_severity(image_bytes)
    severity_line = f"متاثرہ حصہ تقریباً {int(pct)} فیصد ہے اور شدت {LEVEL_UR[level]} ہے۔ "

    low, demo = False, False
    sources, ai = [], False
    try:
        disease, conf = predict_crop(crop, image_bytes)
    except Exception:
        disease, conf, demo = "Unknown", 0.0, True

    if demo:
        advice = "اس فصل کا ماڈل ابھی دستیاب نہیں۔ براہ کرم زرعی ماہر سے رجوع کریں۔"
    elif disease is None or conf < CONF_MIN:
        low = True
        disease = disease or "Unknown"
        advice = ("ماڈل کو بیماری کے بارے میں یقین نہیں ہے۔ "
                  "براہ کرم زرعی ماہر یا محکمہ زراعت سے رجوع کریں۔")
    elif disease.lower() == "healthy":
        advice = "تصویر میں پودا صحت مند نظر آتا ہے۔ فصل کی باقاعدہ نگرانی جاری رکھیں۔"
    else:
        # pehle RAG (knowledge base + LLM), na chale to purani hard-coded salah
        rag_text = None
        if generate_advice_urdu:
            rag_text, sources = generate_advice_urdu(crop, disease, level, pct)
        ai = bool(rag_text)
        if not rag_text and sources_for:
            sources = sources_for(crop, disease)
        advice = severity_line + (rag_text or get_advice_urdu(disease, level))

    filename = f"advice_{uuid.uuid4().hex[:8]}.mp3"
    text_to_urdu_audio(advice, filename)
    return {"disease": disease, "conf": conf, "pct": pct, "level": level,
            "advice": advice, "audio": filename, "low": low, "demo": demo,
            "sources": sources, "ai": ai}


@app.get("/")
def home():
    return {"message": "CropCare AI backend chal raha hai"}


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/auth/login")
def login(data: LoginRequest):
    if data.email != DEMO_USER["email"] or data.password != DEMO_USER["password"]:
        raise HTTPException(status_code=401, detail="Email ya password galat hai.")
    return {"success": True, "message": "Login successful (demo account).",
            "user_name": DEMO_USER["name"]}


@app.post("/api/diagnose")
async def diagnose(crop: str = Form(...), image: UploadFile = File(...)):
    crop = crop.lower()
    if crop not in ALLOWED_CROPS:
        raise HTTPException(status_code=400, detail="Crop sirf wheat ya sugarcane ho sakti hai.")
    r = run_pipeline(crop, await image.read())
    return {
        "is_demo": r["demo"],
        "crop": crop,
        "disease": r["disease"],
        "confidence": round(r["conf"] * 100, 1),
        "affected_area": r["pct"],
        "severity": r["level"],
        "low_confidence": r["low"],
        "advice": r["advice"],
        "sources": r["sources"],
        "ai_generated": r["ai"],
        "audio_file": f"/api/audio/{r['audio']}",
    }


@app.get("/api/audio/{filename}")
def get_audio(filename: str):
    path = os.path.join(AUDIO_DIR, os.path.basename(filename))
    if not os.path.isfile(path):
        raise HTTPException(status_code=404, detail="Audio file nahi mili.")
    return FileResponse(path, media_type="audio/mpeg")


# purana simple demo page (demo.html) isi pipeline se chalta hai
@app.post("/predict")
async def predict(crop: str, file: UploadFile = File(...)):
    r = run_pipeline(crop.lower(), await file.read())
    return {
        "crop": crop,
        "disease": r["disease"] + (" (low confidence)" if r["low"] else ""),
        "confidence": r["conf"],
        "severity_percent": r["pct"],
        "severity_level": r["level"],
        "advice": r["advice"],
        "audio_url": f"/api/audio/{r['audio']}",
    }


app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")