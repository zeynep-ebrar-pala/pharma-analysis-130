import streamlit as st
import os
import io
import time
import tempfile
import pandas as pd
import re
from PIL import Image
from dotenv import load_dotenv
from gtts import gTTS

# Import backend modules safely
try:
    from backend.ai_engine import (
        analyze_image_with_gemini, 
        analyze_drug_with_groq, 
        analyze_interaction_with_groq, 
        analyze_symptoms_with_groq,
        analyze_dosage_with_groq
    )
    from backend.web_tools import (
        search_drug_info,
        search_pharmacy_stock,
        get_duty_pharmacies,
        get_drug_image_url
    )
    from backend.report_gen import generate_pdf_report
except ImportError as e:
    st.error(f"Kritik Sistem Hatası: {e}")
    st.stop()

# --- Initialization ---
load_dotenv()

# Session State for Language and UI
if 'lang' not in st.session_state:
    st.session_state.lang = "Türkçe"
if 'show_camera' not in st.session_state:
    st.session_state.show_camera = False

# --- Translations ---
texts = {
    "Türkçe": {
        "app_name": "PharmaSense Pro",
        "nav": "MENÜ",
        "menu_items": ["🔍 Akıllı Analiz", "🛡️ Risk Radarı", "🩺 Belirti Sorgula", "⚖️ Dozaj Rehberi", "📅 Hatırlatıcı", "🏥 Eczane & Stok"],
        "history": "📜 GEÇMİŞ",
        "clear": "🗑️ Temizle",
        "hero_vision": "PharmaSense Vision",
        "hero_vision_intro": "İlacınızı tarayın, detayları anında öğrenin.",
        "input_label": "📥 VERİ GİRİŞİ",
        "tabs": ["📸 Fotoğraf", "📁 Dosya", "⌨️ Arama"],
        "start_btn": "⚡ ANALİZİ BAŞLAT",
        "report_header": "📊 ANALİZ RAPORU",
        "not_found": "### 🌟 Size Yardımcı Olmak İstiyorum!\n\nİlacı tanıyamadım. Lütfen ismi manuel yazın veya daha net bir fotoğraf çekin.",
        "status_processing": "🧬 Analiz ediliyor...",
        "status_done": "✨ Hazır!",
        "pharmacy_btn": "🔍 STOK VE NÖBETÇİ KONTROLÜ"
    }
}

L = texts[st.session_state.lang]

st.set_page_config(page_title=L["app_name"], page_icon="💊", layout="wide")

# Load CSS
if os.path.exists("frontend/styles.css"):
    with open("frontend/styles.css", "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if 'history' not in st.session_state: st.session_state.history = []
if 'current_result' not in st.session_state: st.session_state.current_result = None

# --- Sidebar ---
with st.sidebar:
    st.markdown(f'<h1 style="color: #10b981; text-align:center;">PharmaSense</h1>', unsafe_allow_html=True)
    menu = st.radio(L["nav"], L["menu_items"], label_visibility="collapsed")
    st.divider()
    if st.button(L["clear"], use_container_width=True):
        st.session_state.history = []
        st.rerun()

def show_hero(title, intro):
    st.markdown(f'<h1 class="hero-title">{title}</h1>', unsafe_allow_html=True)
    st.markdown(f'<p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">{intro}</p>', unsafe_allow_html=True)

def extract_name(text):
    m = re.search(r"(?:İlaç Adı|Drug Name|Name):\s*\**([^\n\*]+)\**", text, re.I)
    return m.group(1).strip() if m else "Unknown"

# --- Pages ---

def page_vision():
    # Hero is now more subtle and integrated
    st.markdown(f'<h1 class="hero-title" style="font-size:2.5rem; margin-bottom:2rem;">{L["app_name"]} <span style="color:var(--primary-green)">Vision</span></h1>', unsafe_allow_html=True)
    
    c1, c2 = st.columns([1, 1.2], gap="large")
    with c1:
        st.markdown(f'''
            <div class="main-container">
                <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">{L["input_label"]}</h3>
        ''', unsafe_allow_html=True)
        
        tabs = st.tabs(L["tabs"])
        img, name_in = None, None
        with tabs[0]: 
            if not st.session_state.show_camera:
                st.markdown('<div class="camera-btn-container">', unsafe_allow_html=True)
                if st.button("📸 Kamerayı Etkinleştir", use_container_width=True, key="cam_btn"):
                    st.session_state.show_camera = True
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                cam = st.camera_input("İlaç Kutusunu veya Prospektüsü Tarayın")
                if cam: img = cam.getvalue()
                if st.button("❌ Kamerayı Kapat", use_container_width=True):
                    st.session_state.show_camera = False
                    st.rerun()
        with tabs[1]: 
            up = st.file_uploader("Upload", type=["jpg","jpeg","png","webp"])
            if up: img = up.getvalue()
        with tabs[2]: name_in = st.text_input("Aramak istediğiniz ilaç adını yazın...")

        if st.button(L["start_btn"], use_container_width=True):
            if not img and not name_in:
                st.warning("Input required.")
            else:
                with st.status(L["status_processing"], expanded=True) as status:
                    try:
                        if name_in:
                            name = name_in.strip()
                            is_symptom = any(x in name.lower() for x in ["ateş", "ağrı", "sancı", "var", "miyim", "mıyım", "nasıl", "ne yapm", "öksürük", "halsiz", "karnım", "başım", "midem"])
                            if is_symptom:
                                res = analyze_symptoms_with_groq(name, GROQ_API_KEY)
                                st.session_state.current_result = {"name": "Semptom Analizi", "report": res, "img": img}
                                status.update(label="Semptom Tespit Edildi!", state="complete")
                                return

                            raw = f"İlaç Adı: {name}"
                        else:
                            raw = analyze_image_with_gemini(img, GEMINI_API_KEY)
                            
                            # Validation Check
                            if "GECERSIZ_GORSEL" in raw:
                                st.warning("⚠️ Lütfen sadece geçerli bir ilaç kutusu veya prospektüs fotoğrafı yükleyiniz. Girdiğiniz görsel analiz için uygun bulunamadı.")
                                status.update(label="Analiz Durduruldu", state="error")
                                return
                                
                            name = extract_name(raw)
                        
                        name_lower = name.lower()
                        is_unknown = any(x in name_lower for x in ["unknown", "bilinmeyen", "tespit edilemedi", "bulunamadı"]) or len(name) < 2
                        
                        if is_unknown and not name_in:
                            st.session_state.current_result = {"name": "Unknown", "report": L["not_found"], "img": img}
                        else:
                            # If manual input is provided, we trust it more and search anyway
                            web = search_drug_info(name)
                            ref_img = get_drug_image_url(name)
                            report = analyze_drug_with_groq(name, web, GROQ_API_KEY)
                            st.session_state.current_result = {
                                "name": name, 
                                "report": report, 
                                "img": img,
                                "ref_img": ref_img
                            }
                            if {"name": name} not in st.session_state.history:
                                st.session_state.history.append({"name": name})
                        
                        status.update(label=L["status_done"], state="complete")
                    except Exception as e:
                        st.error(f"Error: {e}")
                        status.update(label="Error", state="error")
        st.markdown("""
                <div class="info-box-premium">
                    <p style="color: #064e3b; font-size: 0.95rem; margin-bottom: 0;">
                        <b>✨ Akıllı Sistem Bilgisi:</b> Bu uygulama herhangi bir kısıtlı listeye bağlı değildir. 
                        <b>Llama 3.3</b> ve <b>Gemini 1.5</b> modelleri ile tüm dünyadaki ilaçları 
                        gerçek zamanlı analiz edebilir.
                    </p>
                </div>
            </div>
        """, unsafe_allow_html=True)

    with c2:
        if st.session_state.current_result:
            res = st.session_state.current_result
            st.markdown(f'''
                <div class="main-container">
                    <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">{L["report_header"]}</h3>
            ''', unsafe_allow_html=True)
            
            if res["name"] == "Unknown":
                st.warning(res["report"])
            else:
                st.markdown(f"### 📋 {res['name']}")
                
                # Side-by-side images: Original vs Reference
                col_a, col_b = st.columns(2)
                with col_a:
                    if res['img']: st.image(res['img'], caption="Sizin Görseliniz", use_container_width=True)
                with col_b:
                    if res.get('ref_img'): st.image(res['ref_img'], caption="Referans Görsel", use_container_width=True)
                
                # Professional report rendering
                st.markdown(f'''
                    <div class="report-box">
                        {res["report"].replace("\n", "<br>")}
                    </div>
                ''', unsafe_allow_html=True)
                
                ca, cb = st.columns(2)
                with ca:
                    if st.button("🔊 Sesli Oku"):
                        tts = gTTS(text=res['report'].replace("*",""), lang='tr')
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                            tts.save(f.name); st.audio(f.name)
                with cb:
                    pdf_bytes = generate_pdf_report(res['name'], res['report'])
                    if pdf_bytes:
                        st.download_button("📄 PDF İndir", pdf_bytes, f"{res['name']}.pdf", use_container_width=True)
                    else:
                        st.error("PDF Raporu oluşturulamadı.")
            st.markdown('</div>', unsafe_allow_html=True)

# Other pages simplified
def page_other(title, intro, p_label, func_type):
    show_hero(title, intro)
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    if func_type == "pharmacy":
        st.markdown(f'<div style="text-align:center; padding:3rem; background:#f0fdf4; border-radius:30px; border:2px dashed #10b981;"><h4>Google Maps</h4><a href="https://www.google.com/maps/search/nöbetçi+eczane" target="_blank"><button class="stButton">{L["pharmacy_btn"]}</button></a></div>', unsafe_allow_html=True)
    else:
        inp = st.text_area(p_label)
        if st.button("Send"):
            with st.spinner("Wait..."):
                if func_type == "interaction": res = analyze_interaction_with_groq([x.strip() for x in inp.split(',')], GROQ_API_KEY)
                else: res = analyze_symptoms_with_groq(inp, GROQ_API_KEY)
                st.markdown(f'<div class="info-card">{res}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Router
m = menu
if m == L["menu_items"][0]: 
    page_vision()
elif m == L["menu_items"][1]: 
    st.markdown(f'''
        <div class="main-container">
            <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">Risk Radarı</h3>
            <p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">İlaç etkileşimlerini kontrol edin.</p>
    ''', unsafe_allow_html=True)
    inp = st.text_area("İlaç listesini araya virgül koyarak yazın (Örn: Parol, Aspirin)")
    if st.button("Etkileşimleri Analiz Et", use_container_width=True):
        res = analyze_interaction_with_groq([x.strip() for x in inp.split(',')], GROQ_API_KEY)
        st.markdown(f'<div class="report-box">{res}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif m == L["menu_items"][2]: 
    st.markdown(f'''
        <div class="main-container">
            <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">Belirti Sorgula</h3>
            <p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">Semptomlarınızı anlatın, uzman önerileri alın.</p>
    ''', unsafe_allow_html=True)
    inp = st.text_area("Belirtilerinizi detaylıca yazın...")
    if st.button("Analiz Et", use_container_width=True):
        res = analyze_symptoms_with_groq(inp, GROQ_API_KEY)
        st.markdown(f'<div class="report-box">{res}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif m == L["menu_items"][3]: 
    st.markdown(f'''
        <div class="main-container">
            <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">Dozaj Rehberi</h3>
            <p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">Yaş ve kiloya göre güvenli dozaj hesabı.</p>
    ''', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1: d_name = st.text_input("İlaç Adı")
    with c2: d_age = st.number_input("Yaş", min_value=0, max_value=120)
    with c3: d_weight = st.number_input("Kilo (kg)", min_value=0, max_value=200)
    if st.button("Dozajı Hesapla", use_container_width=True):
        res = analyze_dosage_with_groq(d_name, d_weight, d_age, GROQ_API_KEY)
        st.markdown(f'<div class="report-box">{res}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif m == L["menu_items"][4]: 
    st.markdown(f'''
        <div class="main-container">
            <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">Hatırlatıcı</h3>
            <p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">İlaç saatlerinizi planlayın.</p>
    ''', unsafe_allow_html=True)
    if 'reminders' not in st.session_state: st.session_state.reminders = []
    col1, col2 = st.columns(2)
    with col1: r_name = st.text_input("İlaç Adı")
    with col2: r_time = st.time_input("Saat")
    if st.button("Ekle", use_container_width=True):
        st.session_state.reminders.append({"name": r_name, "time": r_time})
    
    if st.session_state.reminders:
        st.table(pd.DataFrame(st.session_state.reminders))
    st.markdown('</div>', unsafe_allow_html=True)

elif m == L["menu_items"][5]: 
    st.markdown(f'''
        <div class="main-container">
            <h3 style="color:#064e3b; margin-bottom:1.5rem; text-align:center; font-family: 'Outfit', sans-serif; font-weight:800;">Eczane & Stok</h3>
            <p style="text-align:center; color:#64748b; margin-top:-1rem; margin-bottom:2rem;">İlaç stoku ve nöbetçi eczane kontrolü.</p>
    ''', unsafe_allow_html=True)
    city = st.text_input("Şehir/İlçe girin (Örn: Ankara Gölbaşı)")
    drug = st.text_input("Aradığınız İlaç (Opsiyonel)")
    if st.button(L["pharmacy_btn"], use_container_width=True):
        with st.spinner("Aranıyor..."):
            if drug:
                stock_info = search_pharmacy_stock(drug, city)
                st.markdown(f'<div class="report-box">{stock_info}</div>', unsafe_allow_html=True)
                maps_url = f"https://www.google.com/maps/search/{city.replace(' ', '+')}+{drug.replace(' ', '+')}+eczaneleri"
                st.markdown(f'<a href="{maps_url}" target="_blank"><button class="stButton" style="width:100%">📍 {drug} Bulunan Eczaneleri Haritada Gör</button></a>', unsafe_allow_html=True)
            
            duty_info = get_duty_pharmacies(city)
            st.markdown(f'<div class="report-box">{duty_info}</div>', unsafe_allow_html=True)
            duty_maps_url = f"https://www.google.com/maps/search/{city.replace(' ', '+')}+nobetci+eczane"
            st.markdown(f'<a href="{duty_maps_url}" target="_blank"><button class="stButton" style="width:100%">🏥 {city} Nöbetçi Eczaneleri Haritada Gör</button></a>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
    <div style="position: fixed; bottom: 0; left: 0; width: 100%; background: rgba(255, 255, 255, 0.8); backdrop-filter: blur(5px); text-align: center; padding: 10px; font-size: 0.8rem; color: #64748b; border-top: 1px solid rgba(0,0,0,0.05); z-index: 100;">
        © 2026 PharmaSense Pro | <b>Geliştirici: Zeynep Ebrar PALA</b> | Sağlıklı Günler Dileriz
    </div>
    <div style="margin-bottom: 50px;"></div>
""", unsafe_allow_html=True)
