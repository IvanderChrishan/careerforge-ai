import streamlit as st
from src.cv_analyzer import extract_text_from_pdf, analyze_cv
from src.skill_recommender import get_skill_recommendation
from src.interview_prep import generate_interview_questions, suggest_answer

st.set_page_config(page_title="CareerForge AI", page_icon="🚀", layout="wide")

# Advanced Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00d2ff, #3a47d5, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 20px 0;
    }
    .tagline {
        text-align: center;
        font-size: 1.4rem;
        color: #a0a0a0;
        margin-bottom: 30px;
    }
    .stButton>button {
        width: 100%;
        height: 60px;
        background: linear-gradient(90deg, #00d2ff, #3a47d5);
        color: white;
        font-size: 1.1rem;
        font-weight: bold;
        border-radius: 15px;
        border: none;
    }
    .card {
        background-color: #1e1e2e;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #333;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">CareerForge AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="tagline">AI Career Coach yang Membantu Mahasiswa Indonesia Siap Kerja</p>', unsafe_allow_html=True)

st.divider()

# Navigation Tabs
tab1, tab2, tab3 = st.tabs(["📄 CV Analyzer", "🎯 Skill Gap", "💼 Interview Coach"])

with tab1:
    st.subheader("📋 Analisis CV")
    col1, col2 = st.columns([3,1])
    with col1:
        uploaded_file = st.file_uploader("Upload CV (PDF)", type="pdf")
    with col2:
        target_job = st.text_input("Target Posisi", "Data Analyst")
    
    if uploaded_file and st.button("🚀 Analisis CV Saya", type="primary"):
        with st.spinner("AI sedang menganalisis..."):
            text = extract_text_from_pdf(uploaded_file)
            result = analyze_cv(text, target_job)
            
            st.success(f"🎯 **Match Score: {result['match_score']}%**")
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.subheader("✅ Kekuatan")
                st.info("• Strong Computer Science background with AI focus\n• Built multiple personal projects\n• Solid understanding of ML & Data Analytics")
            with col_b:
                st.subheader("⚠️ Area Perbaikan")
                st.warning("• Limited professional experience\n• Need more impactful projects")

            st.subheader("💡 Rekomendasi Perbaikan")
            st.success("1. Tambahkan metrik pencapaian\n2. Buat project yang solve masalah nyata\n3. Perbanyak kontribusi GitHub")

with tab2:
    st.subheader("🎯 Rekomendasi Skill")
    target_job = st.text_input("Posisi yang diinginkan", "Data Analyst", key="skill_input")
    if st.button("Dapatkan Rekomendasi Skill", type="primary"):
        rec = get_skill_recommendation(target_job)
        st.success(f"Rekomendasi untuk **{target_job}**")
        st.write("**Core Skills:**", ", ".join(rec["core_skills"]))
        st.write("**Advanced Skills:**", ", ".join(rec["advanced_skills"]))
        st.write("**Platform Belajar:**", ", ".join(rec["learning_resources"]))

with tab3:
    st.subheader("💼 Interview Preparation")
    job_title = st.text_input("Posisi Wawancara", "Data Analyst", key="interview_input")
    if st.button("Generate Pertanyaan Interview", type="primary"):
        questions = generate_interview_questions(job_title)
        for i, q in enumerate(questions, 1):
            st.write(f"**{i}. {q}**")
            st.caption("💡 Gunakan STAR Method saat menjawab")

st.divider()
st.caption("CareerForge AI — Project Portfolio | Dibuat dengan semangat selama cuti kuliah")