# 💊 PharmaSense Pro: Akıllı Sağlık ve İlaç Asistanı
> İleri Düzey Vision AI ve Klinik Muhakeme Platformu

[English](#-pharmasense-pro-intelligent-healthcare-assistant) | [Türkçe](#-pharmasense-pro-akıllı-sağlık-ve-ilaç-asistanı)

---

## 🇹🇷 Türkçe Tanıtım

PharmaSense Pro, **Google Gemini 1.5 Flash** ile yüksek hassasiyetli bilgisayarlı görü ve **Llama 3.3 (Groq)** ile gelişmiş klinik muhakeme yeteneklerini birleştiren son teknoloji bir tıbbi asistandır. Hem hastalar hem de sağlık profesyonelleri için ilaç tanıma ve etkileşim analizini basitleştirmek üzere tasarlanmıştır.

### 🏗️ Proje Mimarisi

```text
C:.
├── backend/
│   ├── ai_engine.py      # Vision AI ve klinik mantık
│   ├── report_gen.py     # Profesyonel PDF raporlama
│   └── web_tools.py      # Gerçek zamanlı web arama ve eczane bulucu
├── frontend/
│   └── styles.css        # Premium Glassmorphism UI stilleri
├── .env                  # Çevresel değişkenler (Gizli)
├── .gitignore            # Git dışı bırakma listesi
├── requirements.txt      # Bağımlılıklar
├── README.md             # Dökümantasyon
└── streamlit_app.py      # Uygulama giriş noktası
```

### 🌟 Temel Yetenekler

1. **👁️ PharmaVision AI:** İlaç kutularını veya prospektüsleri analiz ederek etken maddeleri, dozajları ve üretici bilgilerini insan düzeyinde doğrulukla tespit eder.
2. **🛡️ Risk Radarı:** Birden fazla ilacın bir arada kullanımındaki olası yan etki ve etkileşim risklerini analiz eder, güvenlik uyarıları sağlar.
3. **🩺 Akıllı Semptom Analizi:** Şefkatli bir yapay zeka rehberliğinde belirtileri değerlendirir, beslenme önerileri sunar ve ilgili uzman doktora yönlendirir.
4. **🏥 Gerçek Zamanlı Eczane Ekosistemi:** DuckDuckGo üzerinden canlı verilerle nöbetçi eczaneleri bulur ve stok durumlarını kontrol eder.

### 🚀 Hızlı Başlangıç

1. **Depoyu Klonlayın:**
   ```bash
   git clone https://github.com/zeynep-ebrar-pala/pharma-analysis-130.git
   cd pharma-analysis-130
   ```
2. **Bağımlılıkları Yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```
3. **API Anahtarlarını Ayarlayın:**
   `.env` dosyası oluşturup anahtarlarınızı ekleyin:
   ```env
   GROQ_API_KEY=anahtariniz
   GEMINI_API_KEY=anahtariniz
   ```
4. **Çalıştırın:**
   ```bash
   streamlit run streamlit_app.py
   ```

---

## 🇺🇸 English Documentation

## 💊 PharmaSense Pro: Intelligent Healthcare Assistant
> Advanced Vision AI & Clinical Reasoning Platform

PharmaSense Pro is a state-of-the-art medical assistant that leverages **Google Gemini 1.5 Flash** for high-precision computer vision and **Llama 3.3 (via Groq)** for advanced clinical reasoning. Designed for both patients and healthcare professionals, it simplifies drug identification and interaction analysis.

### 🏗️ Project Architecture
(Same structure as above)

### 🌟 Key Capabilities

1. **👁️ PharmaVision AI:** Multimodal analysis of medication packaging to extract brand names, active ingredients, and dosages with expert-level precision.
2. **🛡️ Risk Radar:** Advanced pharmacological reasoning to identify potential interactions and safety risks when using multiple medications.
3. **🩺 Intelligent Symptom Analysis:** Empathetic AI-driven guidance for symptom evaluation, including dietary advice and specialist referrals.
4. **🏥 Real-time Pharmacy Ecosystem:** Dynamic search for on-duty pharmacies and local drug availability using DuckDuckGo Search API.

### 🚀 Quick Start

1. **Clone & Setup:**
   ```bash
   git clone https://github.com/zeynep-ebrar-pala/pharma-analysis-130.git
   cd pharma-analysis-130
   pip install -r requirements.txt
   ```
2. **Configure Secrets:**
   Create a `.env` file with your API keys:
   ```env
   GROQ_API_KEY=your_key
   GEMINI_API_KEY=your_key
   ```
3. **Launch:**
   ```bash
   streamlit run streamlit_app.py
   ```

---

## ⚠️ Medical Disclaimer / Tıbbi Uyarı
Bu uygulama bilgilendirme amaçlıdır; tıbbi tavsiye yerine geçmez. / This app is for informational purposes only and is not a substitute for professional medical advice.

---
**Developed by:** [Zeynep Ebrar PALA](https://github.com/zeynep-ebrar-pala)
*Powered by Advanced Agentic Coding - 2026*
