import os
import uuid
from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from backend.voice import text_to_urdu_audio
from backend.advice import get_advice_urdu

try:
    from backend.severity import estimate_severity
except Exception:
    estimate_severity = None
try:
    from backend.classifier import predict_sugarcane
except Exception:
    predict_sugarcane = None

CONF_MIN = 0.70
os.makedirs("audio", exist_ok=True)

app = FastAPI(title="CropCare AI")

LEVEL_UR = {"Mild": "ہلکی", "Moderate": "درمیانی", "Severe": "شدید", "Unknown": "نامعلوم"}

@app.get("/")
def home():
    return {"message": "CropCare AI backend chal raha hai"}

@app.post("/predict")
async def predict(crop: str, file: UploadFile = File(...)):
    image_bytes = await file.read()

    pct, level = 0.0, "Unknown"
    if estimate_severity:
        pct, level = estimate_severity(image_bytes)
    severity_line = f"متاثرہ حصہ تقریباً {int(pct)} فیصد ہے اور شدت {LEVEL_UR[level]} ہے۔ "

    if crop == "sugarcane" and predict_sugarcane:
        disease, confidence = predict_sugarcane(image_bytes)
        if disease is None or confidence < CONF_MIN:
            disease = f"{disease} (low confidence)"
            advice_ur = ("ماڈل کو بیماری کے بارے میں یقین نہیں ہے۔ "
                         "براہ کرم زرعی ماہر یا محکمہ زراعت سے رجوع کریں۔")
        else:
            advice_ur = severity_line + get_advice_urdu(disease, level)
    else:
        # wheat ka classifier abhi tayyar nahi, placeholder
        disease, confidence = "Yellow Rust (placeholder)", 0.0
        advice_ur = severity_line + get_advice_urdu("Yellow Rust", level)

    filename = f"advice_{uuid.uuid4().hex[:8]}.mp3"
    text_to_urdu_audio(advice_ur, filename)

    return {
        "crop": crop,
        "disease": disease,
        "confidence": confidence,
        "severity_percent": pct,
        "severity_level": level,
        "advice": advice_ur,
        "audio_url": f"/audio/{filename}"
    }

app.mount("/audio", StaticFiles(directory="audio"), name="audio")
app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")