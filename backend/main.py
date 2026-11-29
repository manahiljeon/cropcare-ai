import os
import uuid
from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from backend.voice import text_to_urdu_audio
from backend.advice import get_advice_urdu

# severity.py agar maujood hai to asli severity, warna nakli
try:
    from backend.severity import estimate_severity
except Exception:
    estimate_severity = None

os.makedirs("audio", exist_ok=True)

app = FastAPI(title="CropCare AI")

LEVEL_UR = {"Mild": "ہلکی", "Moderate": "درمیانی", "Severe": "شدید", "Unknown": "نامعلوم"}

@app.get("/")
def home():
    return {"message": "CropCare AI backend chal raha hai"}

@app.post("/predict")
async def predict(crop: str, file: UploadFile = File(...)):
    image_bytes = await file.read()

    # severity
    pct, level = 18.5, "Moderate"
    severity_line = ""
    if estimate_severity:
        pct, level = estimate_severity(image_bytes)
        severity_line = f"متاثرہ حصہ تقریباً {int(pct)} فیصد ہے اور شدت {LEVEL_UR[level]} ہے۔ "

    # disease: abhi nakli, classifier tayyar hone par badlenge
    disease, confidence = "Yellow Rust", 0.91

    # salah: knowledge base se
    advice_ur = severity_line + get_advice_urdu(disease, level)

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