import PyPDF2

def extract_text_from_pdf(pdf_file):
    """Ekstrak teks dari file PDF CV"""
    text = ""
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text

def analyze_cv(text, target_job="Data Analyst"):
    """Analisis CV"""
    analysis = f"""
**Analisis CV untuk posisi {target_job}**

**Kekuatan:**
• Background Computer Science dengan fokus AI & Data Analytics
• Sudah punya project mandiri
• Paham dasar Machine Learning dan Data Processing

**Kelemahan:**
• Pengalaman kerja formal masih minim
• Perlu lebih banyak project dengan impact nyata

**Saran Perbaikan:**
1. Tambahkan angka/kpi di setiap project (contoh: "Meningkatkan akurasi model sebesar 18%")
2. Buat project yang solve masalah nyata
3. Perbanyak kontribusi di GitHub
    """
    return {
        "analysis": analysis,
        "match_score": 78
    }