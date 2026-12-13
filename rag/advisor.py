import os
import re
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, "..", ".env"))

from rag.retriever import retrieve

MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# (fasal, bimari) -> knowledge base ki file
KB_MAP = {
    ("wheat", "Yellow Rust"): "wheat_rust.txt",
    ("wheat", "Brown Rust"): "wheat_rust.txt",
    ("wheat", "Powdery Mildew"): "wheat_powdery_mildew.txt",
    ("sugarcane", "RedRot"): "sugarcane_red_rot.txt",
    ("sugarcane", "Rust"): "sugarcane_rust.txt",
}

PROMPT = """You are an agricultural advisory assistant for farmers in Punjab, Pakistan.
Write the advice in simple Urdu (Urdu script), in 4 to 6 short sentences.
Use ONLY the information in CONTEXT. Copy every number, dose and unit exactly as written in the context.
Do not invent products, doses, brand names or facts. Do not use markdown, bullets or symbols.
If the context has no treatment information, say so and advise the farmer to consult the local agriculture department.
End by telling the farmer to follow the label instructions and consult an agriculture expert.

Crop: {crop}
Disease: {disease}
Severity: {level} ({pct}% of the leaf area is affected)

CONTEXT:
{context}
"""


def generate_advice_urdu(crop, disease, level, pct=0):
    """Returns (urdu_text, sources) or (None, []) if RAG cannot answer."""
    api_key = os.getenv("GEMINI_API_KEY")
    kb_file = KB_MAP.get((crop, disease))
    if not api_key or not kb_file:
        return None, []
    try:
        hits = retrieve(disease, crop, level, k=3, file=kb_file)
        if not hits:
            return None, []
        context = "\n\n".join(h["text"] for h in hits)

        from google import genai
        from google.genai import types
        client = genai.Client(api_key=api_key)
        resp = client.models.generate_content(
            model=MODEL,
            contents=PROMPT.format(crop=crop, disease=disease, level=level,
                                   pct=int(pct), context=context),
            config=types.GenerateContentConfig(temperature=0.2, max_output_tokens=700),
        )
        text = (resp.text or "").strip()
        text = re.sub(r"[*#`_>\-]+", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        if len(text) < 20:
            return None, []
        return text, sorted({h["file"] for h in hits})
    except Exception as e:
        print("RAG error:", e)
        return None, []


if __name__ == "__main__":
    import sys
    crop = sys.argv[1] if len(sys.argv) > 1 else "wheat"
    disease = sys.argv[2] if len(sys.argv) > 2 else "Yellow Rust"
    level = sys.argv[3] if len(sys.argv) > 3 else "Moderate"
    text, sources = generate_advice_urdu(crop, disease, level, 18)
    print(text)
    print("Sources:", sources)