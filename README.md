# Smart Job Portal & AI Resume Analyzer

An intelligent, full-stack recruitment platform built with **Django**, **Bootstrap 5**, **pdfplumber**, and **scikit-learn** that automates candidate screening using Natural Language Processing (NLP).

## 🚀 Key Features

*   **Role-Based Access**: Job Seekers, Recruiters, and Admins have customized, premium glassmorphism dashboards.
*   **AI Resume Parser**: Automatically extracts text from uploaded PDF resumes using `pdfplumber` and applies boundary-safe regex matching against a dictionary of 100+ standard technology skills.
*   **Resume Strength Rating**: Rates candidate profile completeness (0-100) based on skills, education history, work experience, and contact details.
*   **AI Match Scoring Engine**:
    *   **Direct Skill Overlap (60% weight)**: Calculates direct intersection between candidate skills and job requirements.
    *   **Semantic Similarity (40% weight)**: Employs **TF-IDF Vectorization** and **Cosine Similarity** (`scikit-learn`) to calculate textual similarity between the resume text and the job description.
*   **Actionable Learning Suggestions**: Dynamically detects missing required skills for job postings and recommends them to candidates on their applications review dashboard.
*   **Analytics Dashboard**: Uses **Chart.js** to visualize platform growth (Job Seekers vs. Recruiters) and recruitment status distributions.

## 🛠️ Technology Stack

*   **Backend**: Python, Django, Django REST Framework
*   **Machine Learning / NLP**: scikit-learn (TF-IDF vectorizer, Cosine Similarity), pdfplumber, Regular Expressions (re)
*   **Frontend**: HTML5 (Django Templates), CSS3 (Glassmorphism design, responsive layouts), Bootstrap 5, Chart.js
*   **Database**: SQLite

## 💻 Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone <your-repository-url>
    cd "Smart Job Portal & AI Resume Analyzer"
    ```

2.  **Activate the virtual environment**:
    *   On Windows:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    *   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

3.  **Install dependencies**:
    ```bash
    pip install django djangorestframework pdfplumber scikit-learn
    ```

4.  **Run migrations**:
    ```bash
    python manage.py makemigrations accounts jobs
    python manage.py migrate
    ```

5.  **Create an Admin Superuser**:
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the development server**:
    ```bash
    python manage.py runserver
    ```
    Open **`http://127.0.0.1:8000/`** in your browser.
