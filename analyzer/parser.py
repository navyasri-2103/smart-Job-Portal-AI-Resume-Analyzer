import re
# pyrefly: ignore [missing-import]
import pdfplumber

# Predefined dictionary of 100+ standard industry skills
SKILL_DICTIONARY = [
    # Programming Languages
    'python', 'javascript', 'java', 'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'swift', 'typescript', 'r', 'sql', 'html', 'css',
    # Web Frameworks
    'django', 'flask', 'fastapi', 'spring boot', 'react', 'angular', 'vue', 'next.js', 'node.js', 'express', 'laravel', 'asp.net',
    # Data Science & AI/ML
    'numpy', 'pandas', 'scikit-learn', 'tensorflow', 'pytorch', 'keras', 'nlp', 'natural language processing', 'deep learning', 'machine learning', 'data analysis', 'tableau', 'power bi',
    # Databases
    'mysql', 'postgresql', 'sqlite', 'mongodb', 'redis', 'oracle', 'cassandra',
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab', 'ci/cd', 'terraform', 'ansible',
    # Mobile
    'flutter', 'react native', 'android', 'ios',
    # Other / Methodologies
    'agile', 'scrum', 'project management', 'communication', 'problem-solving', 'leadership', 'teamwork', 'sdlc'
]

def extract_text_from_pdf(pdf_path):
    """Extracts all text from a PDF file using pdfplumber."""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error parsing PDF: {e}")
    return text

def parse_skills_from_text(text):
    """Searches the text for skills listed in SKILL_DICTIONARY using regular expressions."""
    extracted = []
    text_lower = text.lower()
    for skill in SKILL_DICTIONARY:
        # Check start boundary: prepend \b only if it starts with a word character
        start_boundary = r'\b' if re.match(r'^\w', skill) else ''
        
        # Check end boundary: append \b if it ends with a word character, otherwise check for space/punctuation/end-of-string
        end_boundary = r'\b' if re.match(r'.*\w$', skill) else r'(?=\s|[.,;!?]|$)'
        
        pattern = start_boundary + re.escape(skill) + end_boundary
        if re.search(pattern, text_lower):
            extracted.append(skill)
            
    return list(set(extracted))

def calculate_resume_score(text, extracted_skills):
    """
    Calculates a basic score out of 100 based on completeness:
    - Skill Count (Max 40 points)
    - Structure Checks (Education, Experience sections presence) (Max 40 points)
    - Contact Details presence (Email, Phone) (Max 20 points)
    """
    score = 0
    text_lower = text.lower()
    
    # 1. Skill Score (4 points per skill, max 40)
    score += min(len(extracted_skills) * 4, 40)
    
    # 2. Section Checks
    if any(keyword in text_lower for keyword in ['education', 'university', 'college', 'degree', 'academic', 'bachelor', 'master', 'study']):
        score += 20
    if any(keyword in text_lower for keyword in ['experience', 'employment', 'history', 'work', 'job', 'project', 'position']):
        score += 20
        
    # 3. Contact Details
    # Simple email regex
    if re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text_lower):
        score += 10
    # Simple phone regex
    if re.search(r'\+?\d[\d -]{7,14}\d', text_lower):
        score += 10
        
    return score
