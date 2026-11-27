import os
import uuid
from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from backend.voice import text_to_urdu_audio

os.makedirs("audio", exist_ok=True)

app = FastAPI(title="CropCare AI")

@app.get("/")
def home():
    return {"message": "CropCare AI backend chal raha hai"}

@app.post("/predict")
async def predict(crop: str, file: UploadFile = File(...)):
    # abhi nakli jawab, baad mein asli model aur RAG lagayenge
    advice_ur = "آپ کی فصل میں زرد زنگ کی بیماری پائی گئی ہے۔ بیماری کی شدت درمیانی ہے۔ براہ کرم زرعی ماہر سے مشورہ کریں۔"
    filename = f"advice_{uuid.uuid4().hex[:8]}.mp3"
    text_to_urdu_audio(advice_ur, filename)
    return {
        "crop": crop,
        "disease": "Yellow Rust",
        "confidence": 0.91,
        "severity_percent": 18.5,
        "severity_level": "Moderate",
        "advice": advice_ur,
        "audio_url": f"/audio/{filename}"
    }

app.mount("/audio", StaticFiles(directory="audio"), name="audio")
app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")