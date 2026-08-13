import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_details(resume_text, job_description, required_skills, candidate_skills):
    """
    Calculates match details between a resume and a job description:
    1. Semantic similarity (Cosine similarity using TF-IDF)
    2. Overlapping skills, missing skills, and a compound match score.
    """
    # 1. Calculate Cosine Similarity
    semantic_score = 0
    if resume_text and job_description:
        try:
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform([resume_text, job_description])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
            semantic_score = int(similarity[0][0] * 100)
        except Exception as e:
            print(f"Error calculating TF-IDF similarity: {e}")

    # 2. Skill overlapping
    req_skills_set = set([s.lower().strip() for s in required_skills])
    cand_skills_set = set([s.lower().strip() for s in candidate_skills])
    
    matched_skills = req_skills_set.intersection(cand_skills_set)
    missing_skills = req_skills_set.difference(cand_skills_set)
    
    # Skill overlap percentage
    skill_score = 0
    if req_skills_set:
        skill_score = int((len(matched_skills) / len(req_skills_set)) * 100)
    else:
        # If no skills are listed on the job, it counts as 100% matched
        skill_score = 100

    # 3. Compound score (60% Skill Match, 40% Semantic Text Similarity)
    compound_score = int((skill_score * 0.6) + (semantic_score * 0.4))
    
    return {
        'match_score': compound_score,
        'semantic_score': semantic_score,
        'skill_score': skill_score,
        'matched_skills': list(matched_skills),
        'missing_skills': list(missing_skills),
        'suggestions': list(missing_skills) # Suggestions to learn are the missing skills
    }
