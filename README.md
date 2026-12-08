# CropCare AI – AI-Powered Crop Health Assistant

CropCare AI is a Final Year Project that helps farmers identify wheat and sugarcane leaf diseases from a photo, estimate how much of the leaf is affected, and receive advice in Urdu, including spoken Urdu audio.

> Final Year Project, BS Information Technology, Department of Computer Science & Information Technology, Thal University Bhakkar. Academic prototype.

## Project Information

- **Project name:** CropCare AI
- **Supervisor:** Mr. Tariq Mahmood Danish
- **Duration:** 2023–2027
- **Crops:** Wheat and Sugarcane

## Team Members

| Name | Roll No. | Role |
|---|---|---|
| Aleena Aslam (Team Leader) | ITECF23BSS14 | Frontend, backend API, integration, Urdu voice (gTTS), testing and documentation |
| Manahil Shakeel | ITECF23BSS25 | Severity estimation (OpenCV), advisory and knowledge base |
| Jawaria | ITECF23BSS26 | Dataset preparation, wheat and sugarcane classifier models, model evaluation |

## Problem Statement

Farmers may find it difficult to identify crop diseases early. Delayed or incorrect identification can reduce crop health and yield. CropCare AI provides an image-based disease detection system with guidance in Urdu.

## Objectives

- Detect diseases from wheat and sugarcane leaf images.
- Estimate the affected area of a leaf.
- Provide understandable agricultural guidance in Urdu.
- Convert the Urdu guidance into voice output.
- Make crop health information easier to access.

## Features

- Crop selection (Wheat or Sugarcane)
- Leaf photo upload from device, or camera capture
- Disease prediction with a confidence score (low-confidence warning below 70%)
- Severity estimation: affected leaf area (%) and Mild / Moderate / Severe category
- Urdu advice with audio playback
- Result page showing the uploaded photo
- Advisory page with print / save as PDF
- Responsive design for mobile, tablet and laptop

## Supported Disease Classes

| Crop | Classes |
|---|---|
| Wheat | Healthy, Brown Rust, Yellow Rust, Powdery Mildew |
| Sugarcane | Healthy, Mosaic, Red Rot, Rust, Yellow Leaf Disease |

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

## Current Status

| Module | Status |
|---|---|
| Web user interface (9 pages, responsive) | Done |
| Image upload and preview | Done |
| FastAPI backend (health, login, diagnose, audio) | Done |
| Wheat disease classifier | Working (sample tests done) |
| Sugarcane disease classifier | Working (sample tests done) |
| Severity estimation (OpenCV) | Working |
| Urdu advice text | Working for available diseases |
| Urdu voice output (gTTS) | Working |
| Knowledge base | Initial (wheat rust text) |
| RAG pipeline | In progress |
| Login | Demo account only |
| MySQL database (users, reports, history) | Planned |
| Admin panel | Layout only (demo data) |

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
- **Machine learning:** TensorFlow / Keras (CNN classifiers), OpenCV, NumPy
- **Urdu voice:** Google Text-to-Speech (gTTS)

## Project Structure

```text
group-ui/
├── backend/
│   ├── main.py           # FastAPI app and routes
│   ├── classifier.py     # disease classifiers
│   ├── severity.py       # affected area (OpenCV)
│   ├── advice.py         # Urdu advice
│   ├── voice.py          # Urdu audio (gTTS)
│   └── services/
├── frontend/             # 9 pages, CSS and JavaScript
├── ml/classifier/        # trained models and class names
├── kb/                   # knowledge base
├── docs/                 # screenshots and test results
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

### 1. Clone the repository

```bash
git clone https://github.com/manahiljeon/cropcare-ai.git
cd cropcare-ai
```

### 2. Create and activate a virtual environment (Python 3.11)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install the packages

```powershell
pip install -r requirements.txt
```

### 4. Start the server (from the project root)

```powershell
uvicorn backend.main:app --reload
```

### 5. Open the application

Open `http://127.0.0.1:8000/app/login.html` in the browser.

Demo login: `test@cropcare.com` / `Test1234`

**Notes**
- The first start can take a while, because TensorFlow loads the models.
- Urdu audio needs an internet connection (gTTS).

## Known Limitations

- The wheat model sometimes misclassifies diseases. In testing, Powdery Mildew was predicted as "Healthy".
- The sugarcane model sometimes predicts Mosaic as Yellow Leaf Disease.
- Sample test photos come from the training dataset, so the results may look more accurate than on new photos.
- Accuracy on the notebook test split is about 80% for wheat and 79% for sugarcane. Real farm photos may give lower accuracy.
- Severity is estimated from leaf colour, so soil or dry leaves can also be counted as affected.
- The knowledge base is limited (wheat rust text only), so advice is verified only for some diseases.
- User accounts and report history are not yet saved in MySQL. The history page shows demo data.
- Login uses a demo account only. Real registration is not yet available.

## Future Work

- Retrain the models with more Powdery Mildew and Mosaic photos.
- Test with new photos from farms in Bhakkar.
- Save users, reports and history in a MySQL database.
- Build a real register API with password hashing.
- Add verified documents for sugarcane and other diseases to the knowledge base.
- Complete the RAG (FAISS) based advisory.

## Disclaimer

CropCare AI is an academic decision-support prototype. Its predictions and guidance do not replace advice from a local agricultural or plant-pathology expert.

## Acknowledgment

We thank our supervisor and the Department of Computer Science & Information Technology, Thal University Bhakkar, for their guidance. We also acknowledge the Agriculture Department (Extension), District Bhakkar.

## License

This project is for academic purposes.