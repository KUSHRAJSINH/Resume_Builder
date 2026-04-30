def skill_match_analysis(resume_skills:list,jd_skills:list)->dict:
    """Analyze matched and missing and matched skills """

    resume_set=set(resume_skills)
    jd_set=set(jd_skills)


    matched=sorted(resume_set & jd_set)
    missing=sorted(jd_set - resume_set)

    skill_score=0


    if jd_set:
        skill_score=round((len(matched) / len(jd_set)) * 100, 2)

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "skill_score": skill_score
    }



def final_score(embedding_score: float, skill_score: float) -> float:
    """
    Weighted final score
    """
    return round((0.6 * embedding_score) + (0.4 * skill_score), 2)


def generate_explanation(matched: list, missing: list) -> str:
    """
    Generate human-readable explanation
    """
    explanation = ""

    if matched:
        explanation += f"Strong match in skills like {', '.join(matched)}. "

    if missing:
        explanation += (
            f"Missing important skills such as {', '.join(missing)}. "
            "Improving these can increase the match score."
        )

    if not explanation:
        explanation = "Not enough information to generate explanation."

    return explanation