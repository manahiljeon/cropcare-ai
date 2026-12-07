# CropCare AI – AI-Powered Crop Health Assistant

CropCare AI is a Final Year Project focused on helping farmers identify crop diseases through leaf images and receive simple agricultural guidance in Urdu.

The initial project focuses on **Wheat and Sugarcane** and aims to make crop disease information easier to understand and access.

## Project Information

- **Project Name:** CropCare AI
- **Project Type:** Final Year Project (FYP-I)
- **Department:** Computer Science & Information Technology
- **University:** Thal University Bhakkar
- **Supervisor:** Mr. Tariq Mahmood Danish
- **Project Duration:** 2023–2027

## Team Members

- Aleena Aslam(ITECF23BSS14)
- Manahil Shakeel(ITECF23BSS26)
- Jawaria(ITECF23BSS25)

## Problem Statement

Farmers may face difficulty identifying crop diseases at an early stage. Delayed or incorrect identification can affect crop health and productivity.

CropCare AI aims to provide an image-based disease detection system with Urdu guidance to support farmers in understanding possible crop diseases.

## Main Objectives

- Detect diseases from wheat and sugarcane leaf images.
- Estimate the affected area of a leaf.
- Provide understandable agricultural guidance in Urdu.
- Convert Urdu guidance into voice output.
- Make crop health information easier to access.
  ## 👥 Team Responsibilities

The project is divided among three team members. Each member is responsible for specific modules and tasks.

### 1. Aleena Aslam — Backend, Frontend & Integration
**Assigned Responsibilities:**
- Develop and manage the FastAPI backend.
- Build the frontend interface.
- Implement image upload functionality.
- Integrate disease prediction with the backend.
- Implement Urdu voice output.
- Connect different modules into one working system.

**Remaining Work:**
- Improve backend and frontend integration.
- Test the complete system.
- Fix errors and improve the user experience.

### 2. Manahil Shakeel — Severity Estimation & Advisory System
**Assigned Responsibilities:**
- Develop the crop disease severity estimation module.
- Prepare the agricultural knowledge base.
- Work on disease-related information and advisory.
- Develop the RAG-based advisory system.
- Provide Urdu recommendations for farmers.

**Remaining Work:**
- Improve severity estimation accuracy.
- Expand and verify the agricultural knowledge base.
- Complete and test the RAG pipeline.
- Improve the accuracy of disease recommendations.

### 3. Jawaria — Dataset & Disease Classification
**Assigned Responsibilities:**
- Collect and organize wheat and sugarcane disease datasets.
- Prepare and preprocess leaf images.
- Train and develop disease classification models.
- Work on disease class identification.
- Evaluate model performance.

**Remaining Work:**
- Improve model accuracy.
- Test predictions with different leaf images.
- Evaluate the model on unseen images.
- Improve disease classification performance.

### Team Collaboration

All three team members work together on system integration, testing, debugging, documentation, and improving the overall CropCare AI system.

## Current Project Progress

The following status is based on the current repository documentation. Features still require testing and validation.

| Module | Current Status |
|---|---|
| Web User Interface | Developed |
| Image Upload | Included in the interface |
| FastAPI Backend | Implemented |
| Sugarcane Disease Classifier | Integrated in the documented workflow |
| Wheat Disease Classifier | Integration/testing needs confirmation |
| Disease Severity Estimation | Basic OpenCV implementation |
| Urdu Voice Output | gTTS implementation |
| Agricultural Knowledge Base | Initial content available |
| Advisory System | Basic implementation |
| Full RAG Pipeline | In Progress |
| Login and User History | Planned |
| Admin Panel | Planned |

## Supported Crop Categories

The repository includes the following disease class labels:

### Wheat
- Healthy
- Brown Rust
- Yellow Rust
- Powdery Mildew

### Sugarcane
- Healthy
- Mosaic
- Red Rot
- Rust
- Yellow Leaf

**Note:** The presence of class labels or model files does not by itself confirm prediction accuracy. Both crop classifiers need proper testing with sample images.

## How CropCare AI Works

1. The user selects a crop.
2. The user uploads a leaf image.
3. The system processes the image for disease prediction.
4. The system estimates the affected leaf area.
5. Agricultural guidance is provided where available.
6. Urdu text can be converted into voice output.

## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- FastAPI
- Uvicorn

### Machine Learning and Image Processing
- TensorFlow
- OpenCV
- NumPy
- CNN-based image classification

### Urdu Voice
- Google Text-to-Speech (gTTS)

## Project Structure

```text
CropCare-AI/
│
├── backend/
│   ├── main.py
│   ├── classifier.py
│   ├── severity.py
│   ├── advice.py
│   ├── voice.py
│   └── services/
│
├── frontend/
│
├── ml/
│   └── classifier/
│
├── kb/
│
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/manahiljeon/cropcare-ai.git
cd cropcare-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Backend

```bash
uvicorn backend.main:app --reload
```

### 6. Open the Application

```text
http://127.0.0.1:8000/app
```

**Note:** TensorFlow installation may require additional setup depending on the Python version and operating system. Urdu voice generation requires an internet connection.

## Current Limitations

- The wheat disease prediction workflow needs integration and validation.
- Severity estimation may be affected by lighting, background and image quality.
- Agricultural advice is currently available for limited disease categories.
- The complete Retrieval-Augmented Generation (RAG) pipeline is still under development.
- Login, user history and admin features are planned.
- Model performance needs evaluation using proper testing data.

## Future Improvements

- Complete and validate wheat disease classification.
- Improve disease severity estimation.
- Expand the agricultural knowledge base.
- Develop a complete RAG-based advisory system.
- Verify agricultural recommendations with experts.
- Improve the user interface and user experience.
- Conduct testing with farmers and agriculture experts.
- Add user login and diagnosis history.

## Project Disclaimer

CropCare AI is an academic decision-support prototype. Its predictions and guidance should not replace professional agricultural advice. Agricultural treatment recommendations must be verified with qualified experts and official instructions.

## Acknowledgment

We are thankful to our project supervisor and the Department of Computer Science & Information Technology, Thal University Bhakkar, for their guidance and support.

We also acknowledge the collaboration and support of the Agriculture Department (Extension), District Bhakkar.

## Known Limitations

- **Wheat classifier:** model kuch diseases ko galat pehchanta hai. Test mein Powdery Mildew ko "Healthy" batana (confidence 80.5%) iska example hai.
- **Sugarcane classifier:** Mosaic ko kabhi Yellow Leaf Disease batata hai. Ye bhi test se nazar aaya.
- **Sample tests:** `docs/test-results.md` ki photos dataset se li gayi hain, jo model ko training mein bhi dikhai gayi thi. Is liye results mein accuracy thodi zyada lag sakti hai.
- **Accuracy:** classifier notebooks ke test split par wheat lagbhag 80%, sugarcane lagbhag 79% hai. Real farm photos par ye kam ho sakti hai.
- **Severity (OpenCV):** affected area rang ke hisaab se naapta hai. Mitti ya sookhe patte bhi zyada dikha sakte hain.
- **Knowledge base:** abhi sirf wheat rust ka text hai. Advice sirf kuch diseases ke liye verified hai.
- **Database:** user accounts aur report history abhi MySQL mein save nahi hote, is liye history demo hai.
- **Login:** demo account hai (test@cropcare.com), real registration abhi nahi hai.

## Future Work

- Powdery Mildew aur Mosaic ke liye zyada photos se model dobara train karna.
- Bhakkar ki field ki nayi photos par test karna.
- MySQL database se users, reports aur history ko save karna.
- Register API aur password hashing ko real banana.
- Knowledge base mein sugarcane aur baaqi diseases ke verified documents add karna.
- RAG (FAISS) advisory ko shamil karna.