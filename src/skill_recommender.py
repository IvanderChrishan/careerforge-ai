def get_skill_recommendation(target_job):
    recommendations = {
        "Data Analyst": {
            "core_skills": ["Python", "SQL", "Tableau/Power BI", "Statistics"],
            "advanced_skills": ["Machine Learning", "Big Data", "A/B Testing"],
            "learning_resources": ["Kaggle", "DataCamp", "Coursera"]
        },
        "AI Engineer": {
            "core_skills": ["Python", "PyTorch/TensorFlow", "LLM"],
            "advanced_skills": ["LangChain", "RAG", "MLOps"],
            "learning_resources": ["Hugging Face", "LangChain docs"]
        }
    }
    
    return recommendations.get(target_job, recommendations["Data Analyst"])