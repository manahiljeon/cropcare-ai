# CropCare AI

AI-powered crop health assistant for wheat and sugarcane: disease detection, severity estimation, and RAG-based advisory with Urdu voice output.

Final Year Project, Thal University Bhakkar (BS IT, Fall 2023-2027)
Supervisor: Tariq Mahmood Danish

## Group Members
- Aleena Aslam (ITECF23BSS14)
- Jawaria (ITECF23BSS26)
- Manahil Shakeel (ITECF23BSS25)

## Current Progress (FYP-I)

| Module | Status | Owner |
|---|---|---|
| Web UI (crop selection, image upload, result page) | Working | Manahil |
| FastAPI backend (/predict endpoint) | Working | Manahil |
| Urdu voice advisory (gTTS) | Working | Manahil |
| Severity estimation (OpenCV HSV segmentation) | Working, needs tuning | Manahil |
| Knowledge base (wheat rust, sugarcane red rot) from Punjab Agriculture Dept documents | Started | Manahil |
| Advisory from knowledge base | Working (basic lookup) | Manahil |
| Sugarcane disease classifier (CNN, 5 classes: Healthy, Mosaic, RedRot, Rust, YellowLeaf) | Integrated, low-confidence results are flagged | jiyaDevhub123 |
| Wheat disease classifier | In progress | Group member |
| Full RAG pipeline (embeddings, vector search, LLM) | In progress | Group member |
| Brand-name lookup table | Draft, pending expert verification | Manahil |
| Login, history, admin panel | Planned | - |

Note: for wheat, the disease name shown in the demo is a placeholder until the wheat classifier is integrated.

## How It Works
1. The user selects the crop and uploads a leaf image.
2. The classifier predicts the disease. If confidence is below 70%, the app says it is unsure and refers the user to an agriculture expert.
3. OpenCV colour segmentation estimates the percentage of affected leaf area and a severity level (Mild, Moderate, Severe).
4. Advice is taken from the knowledge base, written in Urdu, and converted to speech.

## How to Run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000/app. Internet is needed for Urdu voice, and TensorFlow is a large install.

## Project Structure
- `backend/`: FastAPI app, severity estimation, classifier loader, advisory, Urdu voice
- `frontend/`: web page
- `kb/`: knowledge base documents
- `ml/classifier/`: sugarcane classifier model and class list

## Known Limitations
- The wheat classifier is not yet integrated; wheat results show a placeholder disease name.
- Severity estimation is affected by field backgrounds such as soil and dry grass; close-up leaf images work best.
- Advice is available only for wheat rust and sugarcane red rot so far; other classes show "information not available".
- Brand names for pesticides are not shown yet. Only generic names from official documents are used, and brand names need verification with the Agriculture Extension Department.
- This is a prototype. Prediction accuracy depends on image quality, lighting and disease stage.

## Sources
- Punjab Agriculture Department, Wheat Production Plan 2025-26
- Punjab Agriculture Department, Sugarcane Production Plan 2025
- DG Pest Warning and QCP Punjab, Pest Alert for Wheat Rust (11-02-2026)
- Long et al. (2023), Classification of wheat diseases using deep learning networks with field and glasshouse images, Plant Pathology 72:536-547

## Disclaimer
Academic decision-support prototype. It does not replace professional agricultural advice. Always follow pesticide label instructions.