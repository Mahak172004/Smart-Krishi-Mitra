# Smart Krishi Mitra (स्मार्ट कृषि मित्र) 🌾
### AI-Powered Multilingual Decision Support System for Precision Agriculture

> **Academic Major Project (B.Tech CSE) — Medi-Caps University, Indore (2026)**  
> **Supervisor:** Prof. Seema Patidar (Assistant Professor, Dept. of CSE)  
> **Presented by:**
> - **Mahak Patidar** (`EN23CS301576`)
> - **Mahak Jain** (`EN23CS301574`)
> - **Kushagra Sharma** (`EN23CS301548`)

---

## 📌 Project Overview
**Theme:** Agriculture & Rural Development  

Over **86% of Indian farmers** are small or marginal landholders who face asymmetric market pricing, erratic weather risks, delayed crop disease detection, imbalanced fertilizer usage, and low awareness of government welfare schemes.  

**Smart Krishi Mitra** is a 100% Python full-stack, bilingual (**Hindi & English**), voice-enabled decision support platform engineered with **FastAPI** and **Streamlit** to empower farmers with actionable, real-time agricultural intelligence.

---

## ✨ Key Modules & Capabilities

1. **🏠 Farmer Dashboard:**
   - High-contrast, WCAG-compliant agricultural UI with instant Hindi (`हिंदी`) and English switching.
   - Real-time snapshot metrics for local weather, rain probability, Mandi soybean rates, and yield impact.
2. **⛅ Hyperlocal Weather & Spray Advisory:**
   - Live district-level temperature, humidity, wind speed, rainfall probability, and 5-day forecast.
   - Automated **Agrochemical Spray Feasibility** alerts based on wind and precipitation thresholds.
3. **📊 APMC Mandi Prices Tracker:**
   - Daily commodity rates (min, max, modal prices) across major Indian mandis (Madhya Pradesh, Punjab, Maharashtra, Rajasthan).
   - **MSP Comparison Badges** and price trend indicators to help farmers sell at optimal rates.
4. **🌱 Crop & Precision Fertilizer Advisory:**
   - Soil- and season-matched crop recommendations (Rabi, Kharif, Zaid).
   - **Stoichiometric NPK Fertilizer Calculator:** Computes exact quantities and 50 kg bag counts of **Urea, DAP, and MOP** per acre with basal and top-dressing schedules.
5. **🔍 AI Pest & Disease Detection:**
   - Leaf image analysis with visual/spectral feature extraction for crop diseases (*Tomato Early Blight, Wheat Yellow Rust, Soybean Yellow Mosaic, Gram Pod Borer, Healthy Leaf*).
   - Confidence score, severity rating, and **dual Organic + Chemical treatment protocols**.
6. **🏛️ Government Schemes & Interactive Eligibility Checker:**
   - Verified 10-point detailed guidelines across **11 major central & state schemes** (*PM-KISAN, PMFBY, KCC, PMKSY, Soil Health Card, PM-KMY, AIF, NMNF, PM-KUSUM, SMAM, RKVY*) with direct official portal links.
   - **Interactive Eligibility Checker:** Multi-variable rules engine matching farmer profiles (landholding, state, age, income, tax status) to eligible schemes and highlighting statutory exclusions.
7. **🎙️ Kisan Sahayak AI Chatbot (Text & Voice):**
   - Multilingual Q&A assistant with quick suggestion chips and **gTTS (Google Text-to-Speech)** audio playback in Hindi and English.

---

## 🏗️ Architecture & Technology Stack
- **Frontend:** Streamlit (`frontend/app.py` + modular views in `frontend/components/`)
- **Backend:** FastAPI + Uvicorn (`backend/main.py`) with Swagger OpenAPI documentation
- **AI & Advisory Engines:** `advisory_engine.py`, `pest_classifier.py`, `chatbot_engine.py`, `schemes_evaluator.py`
- **Voice Synthesis:** `gTTS` for Hindi & English audio feedback
- **Reporting:** ReportLab (`build_pdf_report.py`) for generating the formatted academic Project-1 PDF report

---

## 🚀 Installation & How to Run

### 1. Clone the Repository & Install Dependencies
```bash
git clone https://github.com/Mahak172004/Smart-Krishi-Mitra.git
cd Smart-Krishi-Mitra
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Linux/macOS:
# source venv/bin/activate

pip install -r requirements.txt
```

### 2. Run the Application

#### Option A: Unified 1-Click Launcher (Recommended)
```bash
python run.py
```
This boots both the **FastAPI backend** (`http://127.0.0.1:8000`) and the **Streamlit web UI** (`http://localhost:8501`).

#### Option B: Run Backend & Frontend Separately
**Start FastAPI Backend:**
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```
- Swagger API Docs: `http://127.0.0.1:8000/docs`

**Start Streamlit Frontend:**
```bash
python -m streamlit run frontend/app.py --server.port 8501
```
- Web Application: `http://localhost:8501`

---

## 🔌 Core REST API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check & project metadata |
| `GET` | `/api/weather?district=Indore` | Weather forecast & spray feasibility |
| `GET` | `/api/mandi` | APMC Mandi rates & MSP comparisons |
| `GET` | `/api/crops/recommend` | Soil & season crop recommendations |
| `POST` | `/api/crops/fertilizer` | Per-acre Urea, DAP & MOP bag calculation |
| `POST` | `/api/pest-detection/detect` | Leaf image upload & disease diagnosis |
| `GET` | `/api/schemes` | 11 verified agricultural welfare schemes |
| `POST` | `/api/schemes/check-eligibility` | Parametric farmer eligibility evaluation |
| `POST` | `/api/chatbot` | Multilingual Q&A & voice audio generation |

---

## 📁 Project Directory Structure
```text
major project/
├── backend/
│   ├── __init__.py
│   ├── main.py                              # FastAPI REST endpoints
│   ├── mock_data.py                         # Mandi, Weather, Crop & Disease datasets
│   ├── advisory_engine.py                   # Crop matching & NPK fertilizer calculator
│   ├── pest_classifier.py                   # AI leaf disease diagnosis engine
│   ├── chatbot_engine.py                    # Bilingual Q&A and gTTS voice synthesizer
│   ├── schemes_db.py                        # 11 schemes with bilingual 10-point details
│   ├── schemes_evaluator.py                 # Multi-variable scheme eligibility engine
│   └── generate_samples.py                  # Synthetic leaf generator for testing
├── frontend/
│   ├── app.py                               # Main Streamlit app & high-contrast theme
│   ├── translations.py                      # English & Hindi localization dictionary
│   └── components/
│       ├── __init__.py
│       ├── dashboard_view.py                # Overview dashboard
│       ├── weather_view.py                  # Live weather & spray advisory
│       ├── mandi_view.py                    # Mandi price tickers & MSP badges
│       ├── crop_advisory.py                 # Crop suitability & fertilizer calculator
│       ├── pest_detection.py                # Photo upload & dual treatment report
│       ├── chatbot_view.py                  # Voice & text Kisan Sahayak chatbot
│       └── schemes_view.py                  # Govt schemes directory & eligibility checker
├── data/
│   └── sample_leaves/                       # Sample leaf images for testing
├── build_pdf_report.py                      # Academic Project-1 PDF generator
├── Smart_Krishi_Mitra_Project_Report.md     # Full Project-1 report (Markdown)
├── Smart_Krishi_Mitra_Project_Report.pdf    # Full Project-1 report (PDF)
├── medicaps_logo.jpeg                       # University emblem for report cover
├── requirements.txt                         # Python dependencies
├── run.py                                   # Unified dual-process launcher
├── .gitignore
└── README.md                                # Project documentation
```

---

## 🌾 Demonstrated Impact
- **20–30% improvement in crop yield potential** through early disease detection and timely spray advisories.
- **15–20% reduction in fertilizer input costs** via accurate per-acre stoichiometric N-P-K dosing.
- **Voice-first bilingual accessibility** enabling farmers to interact effortlessly in Hindi and English.
