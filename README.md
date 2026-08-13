# 💡 AI Smart Job Portal & Resume Analyzer

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap 5">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
</p>

An intelligent, full-stack recruitment platform featuring **automated NLP resume parsing**, **rule-based skill extraction**, and **vectorized candidate-to-job matching** built with Django.

---

## 🌟 Key Features

### 👨‍💻 For Job Seekers
*   **Resume Parsing**: Upload PDF resumes; the system automatically extracts raw text.
*   **AI Skill Extraction**: Searches text using boundary-safe regular expressions against a dictionary of **100+ standard technologies** (Python, Docker, React, etc.).
*   **Resume Strength Index**: Computes a completeness rating (0-100) based on skills count, education, work experience, and contact info.
*   **AI Recommendation Feed**: Dynamically recommends jobs from the catalog matching the seeker's skills, sorted by match percentage.

### 🏢 For Recruiters
*   **Job Creation Forms**: Create openings and define required skills as comma-separated tags.
*   **Candidate Sorting Dashboard**: View applications automatically **sorted by AI compatibility scores** (highest match first).
*   **Skill Gaps & Suggestions**: Highlights matched skills and displays a list of **missing skills** for each applicant to highlight candidate skill gaps.
*   **Application Control**: Move applicants through stages (`Applied`, `Under Review`, `Shortlisted`, `Rejected`).

### 📊 For Platform Administrators
*   **Visual Charts Dashboard**: Monitors registration splits (Seekers vs. Recruiters) and job application outcomes using **Chart.js** in a glassmorphism layout.

---

## 🧠 The AI & NLP Match Engine

The platform calculates a compound **Match Score (0-100%)** using a weighted split:

$$\text{Match Score} = (0.6 \times \text{Skill Overlap Score}) + (0.4 \times \text{Semantic Similarity Score})$$

### 1. Skill Overlap Score (60% Weight)
Calculates direct matching between candidate's extracted skills ($C$) and the job's required skills ($R$):

$$\text{Skill Score} = \frac{|C \cap R|}{|R|} \times 100$$

### 2. Semantic Similarity Score (40% Weight)
Uses **TF-IDF (Term Frequency-Inverse Document Frequency) Vectorization** to turn the resume text and the job description text into mathematical vectors, then calculates the **Cosine Similarity**:

$$\text{Similarity}(A, B) = \cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}$$

This identifies candidates who describe their experiences using semantically similar language, even if they don't share exact keyword matches.

---

## 📁 Project Directory Map

```text
├── accounts/               # Custom User & Profile Management
│   ├── forms.py            # Styled SignUp, Login, and Profile Forms
│   ├── models.py           # Custom User, UserProfile, and RecruiterProfile models
│   └── views.py            # Authentication, Dashboard redirects, and PDF parsing hooks
├── analyzer/               # The AI & NLP matching core
│   ├── parser.py           # pdfplumber extractor & regex skills dictionary
│   ├── matcher.py          # TF-IDF & Cosine Similarity logic (scikit-learn)
│   └── views.py            # Platform statistics dashboard aggregation
├── jobs/                   # Job board and applicant routing
│   ├── models.py           # Job openings and Applications tables
│   └── views.py            # Job search indexing and recruiter decision controls
├── job_portal/             # Main Django configurations (settings.py, urls.py)
├── static/                 # Custom CSS stylesheet styles
├── templates/              # Glassmorphic UI layout views (extends base.html)
└── manage.py               # Django runner script
```

---

## 💻 Local Quickstart

### Prerequisites
*   Python 3.10+
*   Git

### Installation Steps

1.  **Clone the repository**:
    ```powershell
    git clone https://github.com/navyasri-2103/smart-Job-Portal-AI-Resume-Analyzer.git
    cd smart-Job-Portal-AI-Resume-Analyzer
    ```

2.  **Activate the Virtual Environment**:
    ```powershell
    # Windows PowerShell
    .\venv\Scripts\Activate.ps1
    ```

3.  **Install Required Libraries**:
    ```powershell
    pip install django djangorestframework pdfplumber scikit-learn
    ```

4.  **Build Database Schema**:
    ```powershell
    python manage.py makemigrations accounts jobs
    python manage.py migrate
    ```

5.  **Create Administrator Superuser**:
    ```powershell
    python manage.py createsuperuser
    ```

6.  **Run Server**:
    ```powershell
    python manage.py runserver
    ```
    Visit **`http://127.0.0.1:8000/`** to interact with the portal!
