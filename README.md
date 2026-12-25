# AI Resume Analyzer and Job Recommendation System

An intelligent resume analysis and job recommendation application that helps users understand how their skills align with different job roles, identify skill gaps, and discover learning opportunities.

## 1. Project Overview

The **AI Resume Analyzer and Job Recommendation System** is a web-based application developed using Python and Streamlit. It analyzes uploaded resumes, extracts technical skills, and compares them with the skills required for different job roles.

The system recommends suitable career roles based on resume content and provides a personalized learning roadmap to help users improve their technical skills.

The project uses Natural Language Processing (NLP) techniques, TF-IDF vectorization, and cosine similarity to perform resume and job-role matching.

## 2. Objectives

- Automatically extract text from PDF and DOCX resumes.
- Clean and preprocess the extracted resume text.
- Identify technical skills using a predefined skill dictionary.
- Recommend suitable job roles based on the skills found in a resume.
- Calculate estimated resume-to-role similarity scores.
- Identify matched and missing skills for selected job roles.
- Generate learning suggestions and resources for missing skills.
- Provide an interactive and user-friendly dashboard.

## 3. Key Features

### Resume Upload and Parsing
- Supports PDF and DOCX resume formats.
- Extracts readable text from uploaded documents.
- Handles empty documents and unsupported file formats with appropriate error messages.

### Text Preprocessing
- Cleans extracted resume text.
- Normalizes text to improve skill identification and matching.

### Technical Skill Extraction
- Identifies technical skills using a predefined skill dictionary.
- Organizes skills into relevant categories.
- Uses keyword matching to identify skills present in the resume.

### Job Role Recommendation
- Compares extracted resume information with predefined job-role requirements.
- Ranks suitable job roles based on estimated matching scores.
- Displays relevant recommendations through the dashboard.

### Skill Gap Analysis
- Displays skills matched with a selected job role.
- Identifies skills that are not detected in the resume.
- Helps users understand areas where further learning may be useful.

### Personalized Learning Roadmap
- Provides learning suggestions for identified skill gaps.
- Includes learning resources, practice activities, and mini-project suggestions.
- Helps users plan their technical skill development.

### Interactive Dashboard
- Built using Streamlit.
- Displays resume analysis results and job recommendations.
- Provides match-score visualizations and detailed skill information.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard |
| Pandas | Data handling and processing |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| NLP techniques | Resume text preprocessing and analysis |
| PDF parsing library | Extracting text from PDF resumes |
| DOCX parsing library | Extracting text from Word documents |
| CSV | Storing job-role and skill datasets |

## 5. Project Structure


## 5. Project Structure

```text
ai_resume_analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── job_roles.csv
│
├── sample_resumes/
│
├── reports/
│
└── tests/
    ├── test_questions.csv
    └── test_cases.csv
```


## 6. System Workflow

1. The user uploads a resume in PDF or DOCX format.
2. The resume parser extracts readable text.
3. The text cleaner preprocesses the extracted content.
4. The skill extractor identifies technical skills.
5. The job matcher compares the resume with predefined job roles.
6. TF-IDF and cosine similarity are used to calculate estimated matching scores.
7. The system displays ranked job recommendations.
8. The user selects a job role to view matched and missing skills.
9. The roadmap generator provides learning suggestions for skill improvement.
10. Results are displayed through the Streamlit dashboard.

## 🏗️ System Architecture

The following diagram illustrates the architecture and workflow of the AI Resume Analyzer and Job Recommendation System.

![AI Resume Analyzer Architecture](docs/AI_Resume_Analyzer_Architecture.webp)

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later installed on your system.
- Visual Studio Code or another Python IDE.
- Required project files and datasets.

### Step 1: Clone the Repository

```bash
git clone https://github.com/AnushkaG-CODER/AI-Resume-Analyzer-and-Job-Recommendation-System.git
```

Alternatively, download the project and extract it to your computer.

### Step 2: Open the Project Folder

Open the `ai_resume_analyzer` folder in Visual Studio Code.


### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

**For Command Prompt:**

```bash
venv\Scripts\activate
```

**For PowerShell:**

```bash
.\venv\Scripts\Activate.ps1
```


### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.


## 8. How to Use the Application

1. Open the application in your browser.
2. Upload your resume in PDF or DOCX format.
3. Click **Analyze My Resume**.
4. View the technical skills extracted from your resume.
5. Explore the recommended job roles and their estimated match scores.
6. Select a job role to view matched and missing skills.
7. Explore the suggested learning roadmap.
8. Download your resume analysis report in PDF format.
9. Use the recommendations to plan your skill development.


## 9. Testing and Validation


| Test Scenario | Expected Behaviour | Status |
|---|---|---|
| Valid PDF resume | Resume is parsed successfully | Passed |
| Valid DOCX resume | Resume is parsed successfully | Passed |
| Technical resume | Relevant job roles are recommended | Passed |
| Resume with missing skills | Missing skills are identified | Passed |
| Learning roadmap generation | Learning suggestions are displayed | Passed |
| Resume without technical skills | Appropriate message is displayed | Passed |
| Unsupported file format | File is rejected | Passed |
| Empty DOCX resume | Appropriate validation error is displayed | Passed |
| File larger than 5 MB | File is rejected with a size-limit message | Passed |
| Normal resume with technical skills | Skills and job recommendations are displayed correctly | Passed |

The application was manually tested using different resume profiles
and document conditions to verify its functionality, input validation,
and error handling.

Test cases and their execution status are maintained in `tests/test_cases.csv`.

## 10. Responsible AI and Limitations

This application is designed to provide career guidance and skill-development suggestions. It is not intended to make hiring, rejection, or employment decisions.

Important considerations:

- Matching scores are estimates based on resume content and predefined job-role requirements.
- Match scores do not represent hiring probability or guarantee job selection.
- A missing keyword does nost necessarily mean that a person lacks the corresponding ability.
- The system may not recognize every skill, synonym, or professional experience.
- Users should verify important recommendations before making career decisions.
- Personal and confidential resume information should be handled securely.
- Sensitive personal attributes such as gender, age, religion, nationality, disability, marital status, and photographs should not be used for job matching.
- API keys and other confidential credentials, if used, must not be committed to a public repository.

## 11. Future Enhancements

- Integrate advanced NLP models for improved skill extraction.
- Add support for more resume formats.
- Expand the job-role and skill datasets.
- Improve recognition of skill synonyms and related technologies.
- Add resume improvement suggestions.
- Introduce user accounts and saved analysis history with appropriate privacy controls.
- Enhance the learning roadmap with additional learning resources.

## 12. Conclusion

The AI Resume Analyzer and Job Recommendation System demonstrates how NLP and machine learning techniques can be applied to career guidance.

By combining resume parsing, technical skill extraction, job-role matching, skill gap analysis, and learning roadmaps, the application helps users better understand their current skills and identify opportunities for improvement.

The project aims to make career exploration and technical skill development more accessible and structured.

---

**Developed by:** Anushka Gundale

**Project:** AI Resume Analyzer and Job Recommendation System
