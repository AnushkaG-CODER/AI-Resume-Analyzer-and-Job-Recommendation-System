
import re
from text_cleaner import clean_resume_text


# ==========================================
# 1. SKILL CATEGORIES
# ==========================================

SKILL_CATEGORIES = {

    "Programming Languages": [
        "python", "java", "c++", "c", "c#", "javascript",
        "typescript", "php", "ruby", "swift", "kotlin",
        "go", "golang", "rust", "r", "scala", "dart",
        "objective-c", "assembly", "bash", "shell scripting",
        "powershell", "perl", "matlab"
    ],

    
"Web Development": [
    "html", "html5", "css", "css3", "bootstrap",
    "tailwind css", "react", "react.js", "angular",
    "vue.js", "next.js", "node.js", "express.js",
    "jquery", "ajax", "rest api", "graphql",
    "json", "xml", "responsive web design",
    "flask", "django", "fastapi"
],


    "Data Science and Analysis": [
        "pandas", "numpy", "matplotlib", "seaborn",
        "plotly", "scipy", "statistics", "data analysis",
        "data visualization", "exploratory data analysis",
        "data cleaning", "data preprocessing",
        "excel", "advanced excel", "power bi",
        "tableau", "looker", "data storytelling",
        "dashboard development", "business intelligence",
        "report generation", "data reporting"
    ],

    "Artificial Intelligence and Machine Learning": [
        "artificial intelligence", "machine learning",
        "deep learning", "supervised learning",
        "unsupervised learning", "reinforcement learning",
        "scikit-learn", "sklearn", "tensorflow",
        "pytorch", "keras", "xgboost", "lightgbm",
        "model training", "model evaluation",
        "feature engineering", "feature selection",
        "natural language processing", "nlp",
        "computer vision", "opencv", "cnn",
        "convolutional neural network", "rnn",
        "recurrent neural network", "lstm",
        "transformers", "hugging face", "generative ai",
        "large language models", "llm", "prompt engineering",
        "rag", "retrieval augmented generation",
        "langchain", "vector databases", "embeddings"
    ],

    "Databases": [
        "sql", "mysql", "postgresql", "sqlite",
        "mongodb", "oracle database", "microsoft sql server",
        "redis", "cassandra", "firebase", "dynamodb",
        "nosql", "database management", "database design"
    ],

    "Software Development": [
        "object oriented programming", "oops",
        "data structures", "data structures and algorithms",
        "algorithms", "software engineering",
        "software development", "debugging",
        "unit testing", "integration testing",
        "agile", "scrum", "design patterns",
        "problem solving", "api development"
    ],

    "Cloud Computing": [
        "aws", "amazon web services", "microsoft azure",
        "google cloud", "gcp", "cloud computing",
        "cloud storage", "ec2", "s3",
        "azure functions", "google cloud platform"
    ],

    "DevOps and Deployment": [
        "git", "github", "gitlab", "bitbucket",
        "docker", "kubernetes", "jenkins",
        "github actions", "ci/cd", "linux",
        "terraform", "ansible", "nginx",
        "apache", "deployment", "virtualization"
    ],

    "Development Tools": [
        "visual studio code", "vs code",
        "jupyter notebook", "google colab",
        "pycharm", "intellij idea", "eclipse",
        "postman", "figma", "notion",
        "anaconda", "spyder", "command line",
        "terminal"
    ],

    "Mobile App Development": [
        "android development", "ios development",
        "android studio", "flutter", "react native",
        "kotlin multiplatform", "xamarin",
        "mobile app development"
    ],

    "Cybersecurity": [
        "cybersecurity", "network security",
        "ethical hacking", "penetration testing",
        "cryptography", "encryption",
        "vulnerability assessment", "wireshark",
        "kali linux", "firewalls", "siem",
        "identity and access management"
    ],

    "Networking": [
        "computer networks", "networking",
        "tcp/ip", "dns", "dhcp", "http",
        "https", "routing", "switching",
        "network protocols", "ccna"
    ],

    "Big Data and Data Engineering": [
        "big data", "apache spark", "pyspark",
        "hadoop", "apache kafka", "airflow",
        "etl", "data pipelines", "data warehousing",
        "snowflake", "databricks", "hive",
        "apache flink"
    ],

    "Testing and Automation": [
        "selenium", "pytest", "junit",
        "automation testing", "manual testing",
        "software testing", "test automation",
        "cypress", "playwright", "robot framework"
    ],

    "Mathematics and Core Concepts": [
        "linear algebra", "calculus",
        "probability", "probability and statistics",
        "discrete mathematics", "optimization",
        "numerical methods", "graph theory"
    ]
}


# ==========================================
# 2. SKILL ALIASES
# ==========================================

# Alternative names are mapped to one standard skill name.

SKILL_ALIASES = {

    "scikit-learn": ["sklearn", "scikit learn"],

    "power bi": ["powerbi"],

    "exploratory data analysis": ["eda"],

    "natural language processing": ["nlp"],

    "convolutional neural network": ["cnn"],

    "recurrent neural network": ["rnn"],

    "large language models": ["llm", "llms"],

    "retrieval augmented generation": ["rag"],

    "object oriented programming": ["oop"],

    "data structures and algorithms": ["dsa"],

    "visual studio code": ["vscode"],

    "amazon web services": ["aws"],

    "google cloud platform": ["gcp"],

    "microsoft azure": ["azure"],

    "apache spark": ["spark"],

    "apache kafka": ["kafka"],

    "tailwind css": ["tailwind"],

    "react": ["react.js"],

    "vue.js": ["vue"],

    "node.js": ["nodejs"],

    "express.js": ["express"],

    "next.js": ["nextjs"],

    "advanced excel": ["advanced ms excel"],

    "rest api": ["restful api", "rest apis"],

    "html": ["html5"],

    "css": ["css3"]
}


# ==========================================
# 3. SKILL MATCHING FUNCTION
# ==========================================

def is_skill_present(skill, text):

    # Special matching for C programming.
    if skill == "c":

        pattern = r"(?<!\w)c(?![+#\w])"

        return bool(re.search(pattern, text))

    # Special matching for C++.
    if skill == "c++":

        pattern = r"(?<!\w)c\+\+(?!\w)"

        return bool(re.search(pattern, text))

    # Special matching for C#.
    if skill == "c#":

        pattern = r"(?<!\w)c#(?!\w)"

        return bool(re.search(pattern, text))

    # Special matching for R programming.
    # R is detected only when a programming-related
    # context or RStudio is present.

    if skill == "r":

        pattern = (
            r"\brstudio\b|"
            r"\br\s*studio\b|"
            r"\br\s+(programming|language)\b"
        )

        return bool(re.search(pattern, text))

    # Normal word-boundary matching for other skills.
    pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

    return bool(re.search(pattern, text))


# ==========================================
# 4. MAIN SKILL EXTRACTION FUNCTION
# ==========================================

def extract_skills(resume_text):

    # Clean the resume text.
    cleaned_text = clean_resume_text(resume_text)

    # Convert everything into lowercase.
    cleaned_text = cleaned_text.lower()

    extracted_skills = {}

    # Check every category.
    for category, skills in SKILL_CATEGORIES.items():

        found_skills = []

        for skill in skills:

            found = is_skill_present(skill, cleaned_text)

            # Check alternative names of the skill.
            if skill in SKILL_ALIASES:

                for alias in SKILL_ALIASES[skill]:

                    if is_skill_present(alias, cleaned_text):

                        found = True
                        break

            # Add the skill only once.
            if found and skill not in found_skills:

                found_skills.append(skill)

        # Add category only if skills are found.
        if found_skills:

            extracted_skills[category] = found_skills

    return extracted_skills
