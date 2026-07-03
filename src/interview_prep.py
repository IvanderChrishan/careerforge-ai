def generate_interview_questions(job_title):
    questions = {
        "Data Analyst": [
            "Ceritakan pengalaman kamu menggunakan Python untuk analisis data?",
            "Bagaimana cara kamu menangani data yang missing atau kotor?",
            "Apa itu A/B Testing dan pernahkah kamu melakukannya?"
        ],
        "AI Engineer": [
            "Apa itu RAG dan bagaimana cara kerjanya?",
            "Apa perbedaan antara fine-tuning dan prompt engineering?",
            "Bagaimana kamu mengukur performa model AI?"
        ]
    }
    return questions.get(job_title, questions["Data Analyst"])

def suggest_answer(question):
    return "Jawaban yang baik biasanya mencakup: Situasi, Tugas, Action, Result (STAR Method)."