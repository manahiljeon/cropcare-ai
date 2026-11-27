from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="CropCare AI")

@app.get("/")
def home():
    return {"message": "CropCare AI backend chal raha hai"}

@app.post("/predict")
async def predict(crop: str, file: UploadFile = File(...)):
    # abhi nakli jawab, baad mein asli model lagayenge
    return {
        "crop": crop,
        "disease": "Yellow Rust",
        "confidence": 0.91,
        "severity_percent": 18.5,
        "severity_level": "Moderate",
        "advice": "Yeh nakli salah hai, asli RAG baad mein judega."
    }
app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")