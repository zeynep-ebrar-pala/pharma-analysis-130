from duckduckgo_search import DDGS

def search_drug_info(drug_name):
    """
    Searches DuckDuckGo for real-time information about the drug with multi-stage queries.
    """
    if not drug_name or drug_name.lower() in ["unknown", "bilinmeyen"]:
        return "İlaç ismi belirlenemediği için arama yapılamadı."

    queries = [
        f"{drug_name} ilaç prospektüsü ve kullanım talimatı",
        f"{drug_name} nedir ne işe yarar yan etkileri",
        f"{drug_name} dosage side effects indications",
        f"{drug_name} ilacı prospektüs bilgileri"
    ]
    
    try:
        all_results = ""
        with DDGS() as ddgs:
            for query in queries:
                try:
                    results = ddgs.text(query, max_results=5)
                    if results:
                        for r in results:
                            body = r.get('body', '')
                            title = r.get('title', '')
                            if len(body) > 20:
                                all_results += f"\n- {title}: {body}"
                        
                        if len(all_results) > 800:
                            break
                except Exception as inner_e:
                    print(f"Query error ({query}): {inner_e}")
                    continue
            
            if not all_results:
                return f"'{drug_name}' hakkında internet üzerinde spesifik bir prospektüs bilgisi bulunamadı. Ancak genel farmakolojik bilgilerle analize devam ediliyor."
            
            return all_results
    except Exception as e:
        return f"Arama servisi geçici olarak yanıt vermiyor. Genel bilgiler kullanılacak. Hata: {str(e)}"

def search_pharmacy_stock(drug_name, location):
    """
    Searches for pharmacies that might stock the drug in a given location.
    """
    try:
        with DDGS() as ddgs:
            # More specific query to avoid generic tourism info
            query = f"{location} eczaneleri {drug_name} stok durumu telefon adres"
            results = ddgs.text(query, max_results=5)
            search_text = f"📍 {location} bölgesinde {drug_name} için eczane ve stok araması sonuçları:\n"
            for r in results:
                search_text += f"\n- {r['title']}: {r['body']}"
            return search_text if search_text else "Aradığınız bölgede bu ilaç için spesifik bir stok bilgisi bulunamadı."
    except Exception as e:
        return f"Eczane araması hatası: {str(e)}"

def get_duty_pharmacies(city):
    """
    Searches for duty pharmacies in a specific city/district.
    """
    try:
        with DDGS() as ddgs:
            # Adding 'adres' and 'konum' to force map/directory results
            query = f"{city} bugün nöbetçi eczaneler listesi adres konum telefon"
            results = ddgs.text(query, max_results=8)
            search_text = f"🏥 {city} Nöbetçi Eczaneler ve İletişim Bilgileri:\n"
            for r in results:
                # Filter out generic travel sites if possible by looking for keywords
                body = r.get('body', '').lower()
                if any(x in body for x in ['eczane', 'nöbetçi', 'adres', 'tel:', '0312', '0212']):
                    search_text += f"\n- {r['title']}: {r['body']}"
            return search_text if len(search_text) > 50 else "Şu an için nöbetçi eczane detaylarına ulaşılamadı. Lütfen Google Haritalar linkini kullanın."
    except Exception as e:
        return f"Nöbetçi eczane hatası: {str(e)}"

def get_drug_image_url(drug_name):
    """
    Searches DuckDuckGo for a clear image of the drug packaging.
    """
    try:
        with DDGS() as ddgs:
            results = ddgs.images(f"{drug_name} ilaç kutusu", max_results=1)
            if results:
                return results[0]['image']
        return None
    except:
        return None
