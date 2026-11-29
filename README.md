# CropCare AI

AI-powered crop health assistant for wheat and sugarcane: disease detection, severity estimation, and RAG-based advisory with Urdu voice output.

Final Year Project, Thal University Bhakkar (BS IT, Fall 2023-2027).
Supervisor: Tariq Mahmood Danish

## Group Members
- Aleena Aslam (ITECF23BSS14)
- Jawaria (ITECF23BSS26)
- Manahil Shakeel (ITECF23BSS25)

## Current Progress (FYP-I)

| Module | Status |
|---|---|
| Web UI (crop selection, image upload, result page) | Working |
| FastAPI backend (/predict endpoint) | Working |
| Urdu voice advisory (gTTS) | Working |
| Knowledge base (wheat rust, from Punjab Agriculture Dept documents) | Started |
| Advisory generated from knowledge base | Working (basic lookup) |
| Severity estimation (OpenCV HSV segmentation) | Working (needs tuning) |
| Disease classification (CNN, transfer learning) | In progress (currently a placeholder) |
| Full RAG pipeline (embeddings, vector search, LLM) | In progress |
| Brand-name lookup table | Draft, pending verification with Agriculture Extension |
| Login, history, admin panel | Planned |

Note: disease name and confidence shown in the demo are currently placeholders until the classifier is integrated.

## How to Run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Then open http://127.0.0.1:8000/app (internet is needed for Urdu voice).

## Project Structure
- `backend/`: FastAPI app, severity estimation, advisory, Urdu voice
- `frontend/`: web page
- `kb/`: knowledge base documents (sources: Punjab Agriculture Department production plans and Pest Warning alerts)

## Sources
- Punjab Agriculture Department, Wheat Production Plan 2025-26
- DG Pest Warning and QCP Punjab, Pest Alert for Wheat Rust (11-02-2026)
- Long et al. (2023), Classification of wheat diseases using deep learning networks with field and glasshouse images, Plant Pathology 72:536-547

## Disclaimer
Academic decision-support prototype. It does not replace professional agricultural advice. Always follow pesticide label instructions.