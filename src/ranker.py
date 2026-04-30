import os
from src.parser import extract_text
from src.skill_extractor import extract_skills
from src.embedded import similarity_score   
from src.explainer import (
    skill_match_analysis,
    final_score
)



def rank_resumes(resume_folder:str,jd_path:str):
    """Rank all resumes against a single job descripition"""
    jd_text=extract_text(jd_path)
    jd_skills=extract_skills(jd_text)

    results=[]

    for file in os.listdir(resume_folder):
        file_path = os.path.join(resume_folder, file)

        resume_text = extract_text(file_path)
        resume_skills = extract_skills(resume_text)

        embed_score = similarity_score(resume_text, jd_text)
        analysis = skill_match_analysis(resume_skills, jd_skills)

        score = final_score(embed_score, analysis["skill_score"])

        results.append({
            "resume": file,
            "final_score": score,
            "matched_skills": analysis["matched_skills"],
            "missing_skills": analysis["missing_skills"]
        })

    return sorted(results, key=lambda x: x["final_score"], reverse=True)


def rank_uploaded_resumes(resume_texts: dict, jd_text: str):
    """
    resume_texts: {filename: text}
    """
    jd_skills = extract_skills(jd_text)
    results = []
 
    for name, resume_text in resume_texts.items():
        resume_skills = extract_skills(resume_text)

        embed_score = similarity_score(resume_text, jd_text)
        analysis = skill_match_analysis(resume_skills, jd_skills)

        score = final_score(embed_score, analysis["skill_score"])

        results.append({
            "resume": name,
            "final_score": score,
            "matched_skills": analysis["matched_skills"],
            "missing_skills": analysis["missing_skills"]
        })

    return sorted(results, key=lambda x: x["final_score"], reverse=True)






