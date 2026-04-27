import google.generativeai as genai
from groq import Groq
import base64
import os
import io
from PIL import Image
import easyocr
import numpy as np

# Global OCR reader to avoid re-loading model on every call
_ocr_reader = None

def get_ocr_reader():
    global _ocr_reader
    if _ocr_reader is None:
        # Load reader once for Turkish and English
        _ocr_reader = easyocr.Reader(['tr', 'en'], gpu=False)
    return _ocr_reader

def extract_text_with_ocr(image_bytes):
    """
    Fallback OCR using EasyOCR if Gemini fails.
    """


    try:
        reader = get_ocr_reader()
        # Convert bytes to numpy array for EasyOCR
        img = Image.open(io.BytesIO(image_bytes))
        img_np = np.array(img)
        results = reader.readtext(img_np)
        text = " ".join([res[1] for res in results])
        return text
    except Exception as e:
        return f"OCR Hatası: {str(e)}"

def analyze_image_with_gemini(image_bytes, api_key):
    """
    Uses Gemini 1.5 Flash with advanced prompt for higher accuracy and image validation.
    """
    if not image_bytes:
        return "Görsel verisi yüklenemedi."
        
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        img = Image.open(io.BytesIO(image_bytes))
        
        prompt = """
        Sen uzman bir dijital eczacısın ve görüntü işleme konusunda uzmansın. 
        Bu görseli analiz et ve aşağıdaki adımları izle:
        
        1. DOĞRULAMA ADIMI: 
        Bu görsel bir ilaç kutusu, ilaç şişesi, blister (hap paketi) veya bir ilacın kağıt prospektüsü mü? 
        Eğer değilse (manzara, yemek, rastgele bir nesne vb.), SADECE "HATA: GECERSIZ_GORSEL" yaz ve dur.
        
        2. ANALİZ ADIMI (Eğer ilaçsa):
        - Görseldeki tüm metinleri (en küçükleri dahil) dikkatle oku.
        - Marka adını, etken maddeyi (parasetamol, ibuprofen vb.), dozu (mg/ml) ve formu (tablet, şurup) bul.
        - Logo ve renk tasarımından ilacın kimliğini doğrula.
        
        YANIT FORMATI (SADECE TÜRKÇE):
        İlaç Adı: [İsim]
        Etken Madde: [Madde]
        Form: [Tablet/Şurup vb]
        Dozaj: [mg/ml]
        Firma: [Üretici]
        
        Eğer metinler okunmuyorsa nedenini belirt ama elinden geleni yap. 
        "İlaç Adı: Tespit Edilemedi" ifadesini tanıyamadığın durumlarda kullan.
        """
        
        response = model.generate_content([prompt, img])
        return response.text if response.text else "Görselden metin çıkarılamadı."
    except Exception as e:
        # Fallback to OCR if API fails
        ocr_text = extract_text_with_ocr(image_bytes)
        return f"İlaç Adı: Tespit Edilemedi\n\nOCR ile okunan ham metin:\n{ocr_text}"

def analyze_drug_with_groq(drug_data, web_info, api_key):
    """
    Uses Groq (Llama 3.3) to provide empathetic, clinical, and detailed explanations.
    """
    client = Groq(api_key=api_key)
    
    system_prompt = (
        "Sen şefkatli, bilgili ve son derece profesyonel bir eczacı danışmansın. "
        "Kullanıcıya ismiyle (Sayın Kullanıcı) veya samimi bir dille hitap et. "
        "Bilgilerin tıbbi doğruluğuna önem verirken, hastayı sakinleştiren ve ona kendini değerli hissettiren bir ton kullan. "
        "Sadece Türkçe yanıt ver. Asla İngilizce terimleri açıklamasız bırakma."
    )
    
    user_prompt = f"""
    Lütfen şu ilaç verilerini analiz et ve kapsamlı, sıcak bir rapor hazırla:
    
    Veri: {drug_data}
    Ek İnternet Bilgisi: {web_info}
    
    RAPOR FORMATI VE İÇERİĞİ:
    
    1. 💊 BU İLAÇ NEDİR VE NE İÇİN KULLANILIR?
    - İlacın etken maddesini ve genel amacını (analjezik, antipiretik vb.) açıkla.
    - Hangi ağrılar veya durumlar için (baş ağrısı, ateş, diş ağrısı vb.) kullanıldığını detaylandır. (Minoset örneğindeki gibi kapsamlı ol).
    
    2. 📝 KULLANIM TALİMATI (DETAYLI)
    - Günde kaç adet alınabilir?
    - Aç mı yoksa tok mu alınmalı? (Mideye etkisi nedir?)
    - Günün hangi saatlerinde (sabah, öğlen, akşam) alınması önerilir?
    - İki doz arası kaç saat olmalı?
    
    3. ⚠️ YAN ETKİLER
    - Yaygın görülen yan etkiler nelerdir? (Bulantı, uyku hali vb.)
    - Nadir ama ciddi durumlarda ne yapılmalı?
    
    4. 🥦 DİKKAT EDİLMESİ GEREKENLER
    - Diğer ilaçlarla veya besinlerle (alkol, greyfurt vb.) etkileşimi.
    - Kimler bu ilacı kullanırken ekstra dikkatli olmalı?
    
    5. ✨ ECZACI NOTU
    - Kullanıcıya şifa dileyen, sıcak ve profesyonel bir kapanış cümlesi.
    
    ÖNEMLİ: Teknik terimlerden kaçınmaya çalış, eğer kullanırsan parantez içinde açıkla. MG yerine mutlaka 'tablet/adet' gibi anlaşılır birimler kullan.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.4,
        max_tokens=2048,
    )
    
    return completion.choices[0].message.content

def analyze_interaction_with_groq(drugs_list, api_key):
    """
    Analyzes potential interactions between a list of drugs.
    """
    client = Groq(api_key=api_key)
    
    system_prompt = "Sen uzman bir farmakologsun. Birden fazla ilacın bir arada kullanımının risklerini analiz eder ve kullanıcıyı uyarısın. Yanıtların bilimsel temelli ama anlaşılır olmalı. Sadece Türkçe yanıt ver."
    
    user_prompt = f"""
    Aşağıdaki ilaç listesinin bir arada kullanımını analiz et:
    İlaçlar: {', '.join(drugs_list)}
    
    Analizinde şunlara odaklan:
    1. Bu ilaçlar arasında bilinen ciddi bir etkileşim var mı?
    2. Yan etki riskini artıran durumlar nelerdir?
    3. Kullanıcıya özel tavsiyeler (aç/tok, saat aralığı vb.).
    4. Ciddiyet derecesi (Düşük, Orta, Yüksek).
    
    Her zaman doktoruna danışması gerektiğini vurgula.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
        max_tokens=2048,
    )
    
    return completion.choices[0].message.content

def analyze_symptoms_with_groq(symptoms, api_key):
    """
    Analyzes symptoms and suggests potential causes/drugs.
    """
    client = Groq(api_key=api_key)
    
    system_prompt = "Sen şefkatli bir sağlık rehberisin. Kullanıcının semptomlarını dinlerken onu sakinleştirir, iyileşme sürecinde ona moral verirsin. KESİNLİKLE reçete yazmazsın ancak hastanın kendini daha iyi hissetmesi için güvenli ve destekleyici tavsiyelerde bulunursun."
    
    user_prompt = f"""
    Kullanıcının semptomları: {symptoms}
    
    Bir sağlık danışmanı olarak şu detaylı analizi yap:
    1. **Olası Durumlar**: Belirtiler neye işaret ediyor olabilir? (Sakinleştirici ve bilgilendirici bir dil kullan)
    2. **Beslenme ve Diyet**: Bu belirtiler/hastalık sırasında iyileşmeyi hızlandıracak, tüketilmesi veya kaçınılması gereken besinler nelerdir? (Örn: Zencefil çayı, bol sıvı, yağlı gıdalardan kaçınma vb.)
    3. **Evde Uygulanabilecek Destekler**: Dinlenme, uyku düzeni veya pratik rahatlatıcı öneriler.
    4. **Hangi Doktora Gidilmeli?**: Tam olarak hangi uzmanlık alanına başvurmalı?
    5. **ACİL DURUM (Kırmızı Bayraklar)**: Hangi ek belirtiler olursa vakit kaybetmeden 112 aranmalı veya acile gidilmeli?
    
    Yazının başında ve sonunda bunun bir tıbbi tavsiye olmadığını, teşhis koymadığını kalın harflerle belirt.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.4,
        max_tokens=2048,
    )
    
    return completion.choices[0].message.content

def analyze_dosage_with_groq(drug_name, weight, age, api_key):
    """
    Provides safe dosage guidelines based on age and weight, focusing on pill count.
    """
    client = Groq(api_key=api_key)
    
    system_prompt = "Sen uzman bir pediyatrist ve farmakologsun. Teknik MG değerlerini hastanın anlayacağı 'kaç hap/tablet' diline çevirirsin. Samimi ve net bir dil kullanırsın. Sadece Türkçe yanıt verirsin."
    
    user_prompt = f"""
    İlaç: {drug_name}
    Yaş: {age}
    Kilo: {weight}
    
    Lütfen şu bilgilere göre ÖZ bir dozaj rehberi hazırla:
    1. Bu kilodaki bir kişi tek seferde kaç TABLET/HAP alabilir? (Örn: 1 tablet veya yarım tablet)
    2. Günde en fazla kaç adet içebilir?
    3. Hangi aralıklarla içilmeli?
    
    NOT: Yanıtın sonuna 'Bu bir bilgilendirmedir, lütfen doktorunuzun reçetesine uyun' notunu ekle. Giriş cümlesi yazma.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
        max_tokens=1024,
    )
    
    return completion.choices[0].message.content
