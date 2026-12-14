# CropCare AI: AI-Powered Crop Health Assistant

CropCare AI is a Final Year Project that helps farmers identify crop diseases from leaf images, estimates how severe the infection is, and gives simple agricultural guidance in Urdu text and voice.

The project focuses on **wheat and sugarcane**, two major crops of the Bhakkar region.

## Project Information

- **Project Name:** CropCare AI
- **Project Type:** Final Year Project (FYP-I)
- **Department:** Computer Science & Information Technology
- **University:** Thal University Bhakkar
- **Supervisor:** Mr. Tariq Mahmood Danish
- **Program:** BS Information Technology (2023-2027)

## Team Members

| Name | Roll No |
|---|---|
| Aleena Aslam | ITECF23BSS14 |
| Jawaria | ITECF23BSS26 |
| Manahil Shakeel | ITECF23BSS25 |

## Problem Statement

Farmers may find it hard to identify crop diseases early. Delayed or wrong identification can reduce crop health and yield. CropCare AI provides image-based disease detection, an estimate of how much of the leaf is affected, and guidance in Urdu that can also be listened to.

## Main Objectives

- Detect diseases of wheat and sugarcane from leaf images.
- Estimate the affected leaf area and a severity level (Mild, Moderate, Severe).
- Give understandable agricultural guidance in Urdu.
- Convert the guidance into Urdu voice.
- Flag low-confidence predictions and refer the user to an agriculture expert.

## Team Responsibilities and Contributions

### Aleena Aslam: Web User Interface
- Designed and built the web interface: home, login, register, dashboard, new diagnosis (upload and camera), result, advisory, history and admin pages.
- Image upload with preview, validation, drag and drop.

**Remaining:** connect login, register, history and admin pages to a database (MySQL).

### Manahil Shakeel: Backend, Severity, Advisory and Integration
- FastAPI backend and the diagnosis API (`/api/diagnose`).
- Severity estimation using OpenCV colour segmentation.
- Knowledge base from Punjab Agriculture Department documents, and the advisory lookup.
- Urdu voice output (gTTS).
- Integration of the web interface, classifiers, severity, advisory and voice into one working system.
- Low-confidence handling and honest labelling of uncertain results.

**Remaining:** full RAG pipeline (embeddings, FAISS, LLM), more knowledge base files, severity tuning, verification of pesticide brand names with the Agriculture Extension Department.

### Jawaria: Dataset and Disease Classification
- Prepared the datasets and trained the wheat and sugarcane classification models (training notebooks are in `ml/classifier/`).

**Remaining:** model evaluation (test accuracy, confusion matrix), testing on unseen images.

### Team Collaboration
All three members work together on testing, debugging, documentation and the final report.

## Current Project Progress

| Module | Status | Owner |
|---|---|---|
| Web user interface (all pages) | Developed and connected to the real AI backend | Aleena |
| Image upload | Working | Aleena |
| FastAPI backend | Working | Manahil |
| Sugarcane classifier (5 classes) | Integrated, low-confidence results are flagged | Jawaria (model), Manahil (integration) |
| Wheat classifier (4 classes) | Integrated, accuracy not evaluated yet | Jawaria (model), Manahil (integration) |
| Severity estimation (OpenCV) | Working, needs tuning | Manahil |
| Urdu voice output (gTTS) | Working | Manahil |
| Knowledge base | Wheat rust, wheat powdery mildew and sugarcane red rot | Manahil |
| Advisory system | Basic lookup from the knowledge base | Manahil |
| Full RAG pipeline | In progress | Manahil |
| Login | Demo account only, database pending | Aleena |
| User history and admin panel | Interface only, database pending | Aleena |
| Pesticide brand-name table | Draft, pending expert verification | Manahil |

## Supported Crops and Classes

**Wheat:** Brown Rust, Healthy, Powdery Mildew, Yellow Rust

**Sugarcane:** Healthy, Mosaic, Red Rot, Rust, Yellow Leaf

Model files and class labels do not by themselves confirm prediction accuracy. Both classifiers still need proper evaluation.

## How CropCare AI Works

1. The user selects a crop and uploads a leaf image.
2. The classifier predicts the disease. If confidence is below 70 percent, the app says it is unsure and refers the user to an agriculture expert.
3. OpenCV colour segmentation estimates the percentage of affected leaf area and a severity level.
4. Advice is taken from the knowledge base, written in Urdu, and converted to speech.
5. If advice is not available for a disease, the app says so.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, FastAPI, Uvicorn
- **Machine learning and image processing:** TensorFlow (CNN classification), OpenCV, NumPy
- **Urdu voice:** Google Text-to-Speech (gTTS)

## Project Structure

```text
cropcare-ai/
├── backend/        FastAPI app, classifier loader, severity, advice, voice
├── frontend/       web interface (login, dashboard, diagnosis, result, advisory, history, admin)
│                   demo.html is a simple one-page demo
├── ml/classifier/  trained models, class lists and training notebooks
├── kb/             knowledge base documents
├── requirements.txt
└── README.md
```

## How to Run the Project

```bash
git clone https://github.com/manahiljeon/cropcare-ai.git
cd cropcare-ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Then open `http://127.0.0.1:8000/app/`

Demo login: `test@cropcare.com` / `Test1234` (demo account only).
Upload a JPG or PNG leaf photo. A simple one-page demo is also available at `http://127.0.0.1:8000/app/demo.html`.

Notes: Python 3.11 was used. TensorFlow is a large install. Urdu voice needs an internet connection.

## Current Limitations

- Model accuracy has not been evaluated on a proper test set yet.
- Severity estimation is affected by lighting and background (soil, dry grass); close-up photos of a single leaf work best.
- Advice is available only for wheat rust, wheat powdery mildew and sugarcane red rot. Other diseases show "information not available".
- The full RAG pipeline is not finished. Advice currently comes from a simple lookup.
- Login is a demo account. History and admin pages are not connected to a database yet.
- Pesticide brand names are not shown. Only generic names from official documents are used, and brand names need verification with the Agriculture Extension Department.
- Predictions can be wrong on photos that differ from the training data.

## Future Work

- Complete the RAG pipeline (embeddings, FAISS, LLM).
- Evaluate both classifiers and report accuracy and confusion matrices.
- Expand and verify the knowledge base with agriculture experts.
- Connect login, history and admin to a MySQL database.
- Test with local field images from Bhakkar.

## Sources

- Punjab Agriculture Department, Wheat Production Plan 2025-26
- Punjab Agriculture Department, Sugarcane Production Plan 2025
- DG Pest Warning and QCP Punjab, Pest Alert for Wheat Rust (11-02-2026)
- Long et al. (2023), Classification of wheat diseases using deep learning networks with field and glasshouse images, Plant Pathology 72:536-547

## Disclaimer

CropCare AI is an academic decision-support prototype. Its predictions and guidance do not replace professional agricultural advice. Always follow the label instructions of any pesticide and consult qualified experts.

## Acknowledgment

We thank our supervisor and the Department of Computer Science & Information Technology, Thal University Bhakkar, for their guidance. We also acknowledge the support of the Agriculture Department (Extension), District Bhakkar.