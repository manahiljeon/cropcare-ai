# CropCare AI: AI-Powered Crop Health Assistant

CropCare AI is a Final Year Project that helps farmers identify crop diseases from leaf images, estimates how severe the infection is, and gives simple agricultural guidance in Urdu text and voice.

The project focuses on **wheat and sugarcane**, two major crops of the Bhakkar region.

> Final Year Project, BS Information Technology, Department of Computer Science & Information Technology, Thal University Bhakkar. Academic prototype.

## Project Information

- **Project name:** CropCare AI
- **Supervisor:** Mr. Tariq Mahmood Danish
- **Program:** BS Information Technology (2023-2027)

## Team Members

| Name | Roll No |
|---|---|
| Aleena Aslam (Team Leader) | ITECF23BSS14 |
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
- Responsive design for mobile, tablet and laptop.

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
| Knowledge base | Wheat rust, wheat powdery mildew, sugarcane red rot and sugarcane rust | Manahil |
| Advisory system | Basic lookup from the knowledge base | Manahil |
| Full RAG pipeline | In progress | Manahil |
| Login | Demo account only, database pending | Aleena |
| User history | Saved on the device (browser) for now, MySQL pending | Aleena |
| Admin panel | Interface only, database pending | Aleena |
| Pesticide brand-name table | Draft, pending expert verification | Manahil |

## Supported Crops and Classes

**Wheat:** Brown Rust, Healthy, Powdery Mildew, Yellow Rust

**Sugarcane:** Healthy, Mosaic, Red Rot, Rust, Yellow Leaf

Model files and class labels do not by themselves confirm prediction accuracy. Both classifiers still need proper evaluation.

## Features

- Crop selection (Wheat or Sugarcane)
- Leaf photo upload from the device, or camera capture
- Disease prediction with a confidence score (low-confidence warning below 70%)
- Severity estimation: affected leaf area (%) and Mild / Moderate / Severe category
- Urdu advice with audio playback
- Result page showing the uploaded photo
- Advisory page with print / save as PDF
- Diagnosis history saved on the device
- Responsive design for mobile, tablet and laptop

## How It Works

1. The user selects a crop and uploads a leaf image.
2. The classifier predicts the disease. If confidence is below 70 percent, the app says it is unsure and refers the user to an agriculture expert.
3. OpenCV colour segmentation estimates the percentage of affected leaf area and a severity level.
4. Advice is taken from the knowledge base, written in Urdu, and converted to speech.
5. If advice is not available for a disease, the app says so.

## Sample Test Results

These 5 tests use sample photos from the dataset. See `docs/test-results.md` for details.

| Test | Crop | Actual disease | Predicted disease | Confidence | Affected area | Severity |
|---|---|---|---|---|---|---|
| 1 | Wheat | Yellow Rust | Yellow Rust | 88.3% | 23% | Moderate |
| 2 | Wheat | Brown Rust | Brown Rust | 92.9% | 50.5% | Severe |
| 3 | Wheat | Powdery Mildew | Healthy | 80.5% | 2.1% | Mild |
| 4 | Sugarcane | Red Rot | Red Rot | 97.8% | 25.8% | Moderate |
| 5 | Sugarcane | Mosaic | Yellow Leaf | 97.4% | 91.5% | Severe |

These photos were part of the training data, so these results do not measure real-world accuracy.

## Screenshots

### Login and Dashboard

| Login | Dashboard |
|---|---|
| ![Login](docs/screenshots-v2/01-login.png) | ![Dashboard](docs/screenshots-v2/02-dashboard.png) |

### Wheat Diagnosis

| Upload | Result |
|---|---|
| ![Wheat upload](docs/screenshots-v2/03-diagnosis-wheat.png) | ![Wheat result](docs/screenshots-v2/04-result-wheat.png) |

### Sugarcane, Advisory, History and API

| Sugarcane result | Advisory |
|---|---|
| ![Sugarcane result](docs/screenshots-v2/05-result-sugarcane.png) | ![Advisory](docs/screenshots-v2/06-advisory.png) |

| History | API (Swagger) |
|---|---|
| ![History](docs/screenshots-v2/07-history.png) | ![Swagger](docs/screenshots-v2/08-swagger.png) |

Older screenshots are in `docs/screenshots-v1/`.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python 3.11, FastAPI, Uvicorn, Pydantic
- **Machine learning and image processing:** TensorFlow / Keras (CNN classification), OpenCV, NumPy
- **Urdu voice:** Google Text-to-Speech (gTTS)

## Project Structure

```text
cropcare-ai/
├── backend/        FastAPI app, classifier loader, severity, advice, voice
├── frontend/       web interface (login, dashboard, diagnosis, result, advisory, history, admin)
│                   demo.html is a simple one-page demo
├── ml/classifier/  trained models, class lists and training notebooks
├── kb/             knowledge base documents
├── rag/            retrieval pipeline for the advisory (in progress)
├── docs/           screenshots and test results
├── requirements.txt
└── README.md
```

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks that the server is running |
| POST | `/api/auth/login` | Demo login |
| POST | `/api/diagnose` | Receives crop and leaf image, returns the diagnosis |
| GET | `/api/audio/{filename}` | Returns the Urdu audio file |

Interactive documentation: `http://127.0.0.1:8000/docs`

## How to Run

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

**Notes**
- Python 3.11 was used. TensorFlow is a large install.
- The first start can take a while, because TensorFlow loads the models.
- Urdu voice needs an internet connection (gTTS).

## Known Limitations

- Model accuracy has not been evaluated on a proper test set yet.
- In sample tests, the wheat model predicted Powdery Mildew as "Healthy", and the sugarcane model predicted Mosaic as Yellow Leaf.
- Sample test photos come from the training dataset, so the results may look more accurate than on new photos.
- Severity estimation is affected by lighting and background (soil, dry grass); close-up photos of a single leaf work best.
- Advice is available only for some diseases. Other diseases show "information not available".
- The full RAG pipeline is not finished. Advice currently comes from a simple lookup.
- Login is a demo account. The history page shows only the checks saved on the current device, and the admin page is not connected to a database yet.
- Pesticide brand names are not shown. Only generic names from official documents are used, and brand names need verification with the Agriculture Extension Department.
- Predictions can be wrong on photos that differ from the training data.

## Future Work

- Complete the RAG pipeline (embeddings, FAISS, LLM).
- Evaluate both classifiers and report accuracy and confusion matrices.
- Retrain the models with more Powdery Mildew and Mosaic photos.
- Expand and verify the knowledge base with agriculture experts.
- Connect login, register, history and admin to a MySQL database.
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

## License

This project is for academic purposes.
