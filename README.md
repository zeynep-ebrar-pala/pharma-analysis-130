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

## ⚠️ Tıbbi Uyarı
Bu uygulama yapay zeka destekli bir bilgilendirme aracıdır; profesyonel tıbbi tavsiye, teşhis veya tedavi yerine **geçmez**. Tıbbi durumlarınızla ilgili her türlü sorunuz için mutlaka doktorunuza danışın.

---

# 💊 PharmaSense Pro: Intelligent Healthcare Assistant
> Advanced Vision AI & Clinical Reasoning Platform

PharmaSense Pro is a state-of-the-art medical assistant that leverages **Google Gemini 1.5 Flash** for high-precision computer vision and **Llama 3.3 (via Groq)** for advanced clinical reasoning.

## 🏗️ Project Architecture
(Refer to the Turkish section for the tree structure)

## 🌟 Key Capabilities
1. **👁️ PharmaVision AI:** Identifies active ingredients and dosages from packaging with high accuracy.
2. **🛡️ Risk Radar:** Analyzes potential drug-drug interactions and safety alerts.
3. **🩺 Intelligent Symptom Analysis:** AI-driven symptom checker with supportive guidance.
4. **🏥 Real-time Pharmacy Ecosystem:** Locates on-duty pharmacies and checks stock levels via live search.

---
**Developed by:** [Zeynep Ebrar PALA](https://github.com/zeynep-ebrar-pala)
*Powered by Advanced Agentic Coding - 2026*
