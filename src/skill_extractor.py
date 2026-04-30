import spacy


#load spacy model

nlp= spacy.load("en_core_web_sm")

#skill keywords
SKILL_SET = {
    "python",
    "java",
    "c++",
    "machine learning",
    "ml",
    "deep learning",
    "nlp",
    "data science",
    "sql",
    "javascript",
    "html",
    "css",
    "react",
    "node.js",
    "aws",
    "docker",
    "kubernetes",
    "GEN AI",
    "AGENTIC AI"
    "pandas",
    "numpy",
}
EDUCATION_SET = {
    "bachelor of technology",
    "master of technology",
    "bachelor of science",
    "master of science",
    "BE",
    "b.tech",
    "m.tech",
    "b.sc",
    "m.sc",
    "phd"
}



def extract_skills(text):
    """Extract skills from resume text"""

    text=text.lower()
    doc= nlp(text)
    found_skills=set()
    found_education=set()

    #pharse matching

    for skill in SKILL_SET:
        if skill in text:
            found_skills.add(skill)

    #tokenbase matching

    for token in doc:
        if token.text in SKILL_SET:
            found_skills.add(token.text)
    return sorted(found_skills)

'''
def extract_projects(text):
    """extract projects from resume text"""

    text=text.lower()
    docss= nlp(text)
    found_projects=set()

    for pro in EDUCATION_SET:
        if pro.lower() in text:
            found_projects.add(pro)
    
    #tokenbase matching

    for token in docs:
        if token.text in EDUCATION_SET:
            found_projects.add(token.text)
   
    return sorted(found_projects)


'''                                                                          




def extract_education(text):
    """extract education from resume text"""

    text=text.lower()
    docs= nlp(text)
    found_education=set()

    for edu in EDUCATION_SET:
        if edu.lower() in text:
            found_education.add(edu)
    
    #tokenbase matching

    for token in docs:
        if token.text in EDUCATION_SET:
            found_education.add(token.text)
   
    return sorted(found_education)


    
    



def extract_education(text):
    """extract education from resume text"""

    text=text.lower()
    docs= nlp(text)
    found_education=set()

    for edu in EDUCATION_SET:
        if edu.lower() in text:
            found_education.add(edu)
    
    #tokenbase matching

    for token in docs:
        if token.text in EDUCATION_SET:
            found_education.add(token.text)
   
    return sorted(found_education)


    
    