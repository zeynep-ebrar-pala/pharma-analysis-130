# 💊 PharmaSense Pro: Intelligent Healthcare Assistant
> Advanced Vision AI & Clinical Reasoning Platform

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://pharma-analysis-130.streamlit.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

PharmaSense Pro is a state-of-the-art medical assistant that leverages **Google Gemini 1.5 Flash** for high-precision computer vision and **Llama 3.3 (via Groq)** for advanced clinical reasoning. Designed for both patients and healthcare professionals, it simplifies drug identification and interaction analysis.

---

## 🏗️ Project Architecture

```text
C:.
├── backend/
│   ├── ai_engine.py      # Vision AI & clinical reasoning logic
│   ├── report_gen.py     # Professional PDF generation
│   └── web_tools.py      # Real-time web search & pharmacy locator
├── frontend/
│   └── styles.css        # Premium Glassmorphism UI styles
├── .env                  # Environment variables (Secrets)
├── .gitignore            # Deployment exclusion list
├── requirements.txt      # Dependency manifest
├── README.md             # Documentation
└── streamlit_app.py      # Main application entry point
```

---

## 🌟 Key Capabilities

### 1. 👁️ PharmaVision AI
Using multimodal LLMs, the system analyzes medication packaging or prospectuses to identify active ingredients, dosages, and manufacturers with human-level accuracy.

### 2. 🛡️ Risk Radar (Interactions)
A pharmacological reasoning engine that detects potential contraindications between multiple medications, providing safety alerts and dosage warnings.

### 3. 🩺 Intelligent Symptom Analysis
An empathetic, AI-driven symptom checker that provides supportive guidance, nutritional advice, and directs users to the correct medical specialists.

### 4. 🏥 Real-time Pharmacy Ecosystem
Integrated DuckDuckGo search engine to find "on-duty" (nöbetçi) pharmacies and check drug availability in specific districts.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- API Keys for **Groq** and **Google AI Studio**

### Installation
1. **Clone & Enter:**
   ```bash
   git clone https://github.com/zeynep-ebrar-pala/pharma-analysis-130.git
   cd pharma-analysis-130
   ```
2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment:**
   Create a `.env` file:
   ```env
   GROQ_API_KEY=your_key_here
   GEMINI_API_KEY=your_key_here
   ```
4. **Run Application:**
   ```bash
   streamlit run streamlit_app.py
   ```

---

## ⚠️ Medical Disclaimer
This application is an AI-assisted information tool and **not** a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

---
**Developed by:** [Zeynep Ebrar PALA](https://github.com/zeynep-ebrar-pala)
*Powered by Advanced Agentic Coding - 2026*
