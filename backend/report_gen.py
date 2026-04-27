from fpdf import FPDF
import datetime

class DrugReport(FPDF):
    def header(self):
        # Emerald Header Bar
        self.set_fill_color(16, 185, 129)
        self.rect(0, 0, 210, 40, 'F')
        
        self.set_y(15)
        try:
            self.set_font('helvetica', 'B', 24)
        except:
            self.set_font('Arial', 'B', 24)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, 'PHARMASENSE PRO', 0, 1, 'C')
        
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 10, 'Akilli Ilac Analiz ve Saglik Raporu', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-25)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f'Sayfa {self.page_no()} | Olusturulma: {datetime.datetime.now().strftime("%d/%m/%Y %H:%M")}', 0, 1, 'C')
        self.set_text_color(200, 0, 0)
        self.cell(0, 5, 'UYARI: Bu rapor yapay zeka tarafından uretilmistir. Tibbi tavsiye degildir.', 0, 0, 'C')


def clean_for_pdf(text):
    """
    Cleans markdown and maps Turkish characters to ASCII to prevent PDF crashes.
    Also removes emojis and special characters that fpdf cannot handle.
    """
    if not text: return ""
    tr_map = str.maketrans("ığüşöçİĞÜŞÖÇ", "igusocIGUSOC")
    # Remove markdown bold/headers
    text = text.replace('**', '').replace('###', '').replace('##', '').replace('*', '')
    # Remove emojis and other non-BMP characters
    text = "".join(c for c in text if ord(c) < 65536)
    return text.translate(tr_map)

def generate_pdf_report(drug_name, analysis_text):
    """
    Generates a professional PDF report from the analysis results.
    """
    try:
        pdf = DrugReport()
        pdf.add_page()
        
        # Safe font selection
        try:
            pdf.set_font("Arial", size=12)
        except:
            pdf.set_font("helvetica", size=12)
        
        # Title
        pdf.set_font('helvetica', 'B', 14)
        pdf.cell(0, 10, f'Ilac: {clean_for_pdf(drug_name)}', 0, 1, 'L')
        pdf.ln(5)
        
        # Analysis Content
        pdf.set_text_color(0, 0, 0)
        pdf.set_font('helvetica', '', 12)
        pdf.ln(25) # Space for header

        # Highlighted Drug Name
        pdf.set_font('helvetica', 'B', 16)
        pdf.set_text_color(6, 78, 59)
        pdf.cell(0, 10, f'ANALIZ EDILEN ILAC: {clean_for_pdf(drug_name).upper()}', 0, 1, 'L')
        pdf.set_draw_color(16, 185, 129)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)
        
        pdf.set_font('helvetica', '', 11)
        pdf.set_text_color(40, 40, 40)
        
        # Split by lines and add to PDF
        for line in analysis_text.split('\n'):
            safe_line = clean_for_pdf(line)
            if safe_line.strip():
                if '---' in safe_line:
                    pdf.ln(5)
                    continue
                # If it's a section header
                if any(x in safe_line for x in ['NEDIR', 'REHBERI', 'BESLENME', 'DIKKAT', 'NOTU', 'YAN ETKILER', 'TALIMATI']):
                    pdf.set_font('helvetica', 'B', 12)
                    pdf.set_text_color(6, 78, 59)
                    pdf.ln(4)
                else:
                    pdf.set_font('helvetica', '', 11)
                    pdf.set_text_color(40, 40, 40)
                
                pdf.multi_cell(0, 7, safe_line)
        
        return bytes(pdf.output())
    except Exception:
        # Final fallback: return a very simple PDF bytes object to avoid st.download_button crash
        try:
            fallback_pdf = FPDF()
            fallback_pdf.add_page()
            fallback_pdf.set_font("helvetica", size=12)
            fallback_pdf.cell(0, 10, "Rapor Olusturulamadi - Teknik Hata", 0, 1)
            return bytes(fallback_pdf.output())
        except:
            return b"" # Absolute last resort
