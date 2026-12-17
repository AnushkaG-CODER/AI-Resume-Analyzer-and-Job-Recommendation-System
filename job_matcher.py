import os
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Keep the dataset inside the project's data folder.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JOB_DATASET_PATH = os.path.join(BASE_DIR, "data", "job_roles.csv")


# Different names that represent the same skill.
# The extractor and CSV can use either name; matching uses one standard name.
SKILL_ALIASES = {
    "sklearn": "scikit-learn",
    "natural language processing": "nlp",
    "large language models": "llm",
    "google cloud platform": "google cloud",
    "gcp": "google cloud",
    "amazon web services": "aws",
    "oops": "object oriented programming",
    "data structures and algorithms": "data structures",
    "exploratory data analysis": "data analysis",
    "react.js": "react",
    "vue.js": "vue",
    "node.js": "node.js",
    "express": "express.js",
    "postgres": "postgresql",
    "mssql": "microsoft sql server",
    "ci cd": "ci/cd",
}


# These are alternatives, not separate skills that a candidate must know
# all together. Each group counts as one requirement for that job role.
ROLE_ALTERNATIVES = {
    "Python Developer": [
        ["flask", "django", "fastapi"]
    ],
    "Frontend Developer": [
        ["react", "angular", "vue"]
    ],
    "Business Intelligence Analyst": [
        ["power bi", "tableau", "looker"]
    ],
    "Cloud Engineer": [
        ["aws", "microsoft azure", "google cloud"]
    ],
    "QA Automation Engineer": [
        ["selenium", "cypress", "playwright", "robot framework"]
    ],
}


def normalize_skill(skill):
    """Convert skill names to a consistent format."""
    skill = str(skill).strip().lower()
    return SKILL_ALIASES.get(skill, skill)


def parse_skills(value):
    """Read comma-separated skills from the CSV safely."""
    if pd.isna(value):
        return []

    skills = [
        normalize_skill(skill)
        for skill in str(value).split(",")
        if skill.strip()
    ]

    # Remove duplicates while preserving order.
    return list(dict.fromkeys(skills))


def expand_resume_skills(extracted_skills):
    """Collect skills from all categories and normalize their names."""
    resume_skills = []

    for category_skills in extracted_skills.values():
        for skill in category_skills:
            normalized = normalize_skill(skill)
            if normalized:
                resume_skills.append(normalized)

    return list(dict.fromkeys(resume_skills))


def get_role_alternatives(job_role):
    """Return configured alternative skill groups for a role."""
    return [
        [normalize_skill(skill) for skill in group]
        for group in ROLE_ALTERNATIVES.get(job_role, [])
    ]


def match_resume_with_jobs(extracted_skills):

    # No extracted skills means there is nothing to compare.
    if not extracted_skills:
        return []

    if not os.path.exists(JOB_DATASET_PATH):
        raise FileNotFoundError(
            "Job roles dataset not found: " + JOB_DATASET_PATH
        )

    job_data = pd.read_csv(JOB_DATASET_PATH)

    required_columns = ["job_role", "required_skills", "core_skills"]

    for column in required_columns:
        if column not in job_data.columns:
            raise ValueError(
                f"Missing column in job_roles.csv: {column}"
            )

    resume_skills = expand_resume_skills(extracted_skills)
    resume_skill_set = set(resume_skills)
    resume_text = " ".join(resume_skills)

    results = []

    for _, job in job_data.iterrows():

        job_role = str(job["job_role"]).strip()
        required_skills = parse_skills(job["required_skills"])
        core_skills = parse_skills(job["core_skills"])

        invalid_core_skills = [
            skill for skill in core_skills
            if skill not in required_skills
        ]

        if invalid_core_skills:
            raise ValueError(
                f"Core skills for {job_role} must also appear in "
                f"required_skills: {invalid_core_skills}"
            )

        alternative_groups = get_role_alternatives(job_role)

        # An alternative group is counted as one requirement.
        alternative_members = {
            skill
            for group in alternative_groups
            for skill in group
        }

        # Avoid counting every alternative separately.
        normal_required = [
            skill for skill in required_skills
            if skill not in alternative_members
        ]

        matched_skills = [
            skill for skill in normal_required
            if skill in resume_skill_set
        ]
        missing_skills = [
            skill for skill in normal_required
            if skill not in resume_skill_set
        ]

        matched_alternatives = []
        missing_alternatives = []

        for group in alternative_groups:
            found = [
                skill for skill in group
                if skill in resume_skill_set
            ]

            if found:
                matched_alternatives.extend(found)
            else:
                missing_alternatives.append(
                    "one of: " + " / ".join(group)
                )

        # Include alternative matches in the dashboard's existing fields.
        matched_skills.extend(matched_alternatives)
        missing_skills.extend(missing_alternatives)

        # Core skills are weighted more heavily than supporting skills.
        matched_core_skills = [
            skill for skill in core_skills
            if skill in resume_skill_set
        ]
        missing_core_skills = [
            skill for skill in core_skills
            if skill not in resume_skill_set
        ]

        # Count a core alternative group as covered if any option is found.
        core_alternative_groups = [
            group for group in alternative_groups
            if any(skill in core_skills for skill in group)
        ]

        core_units = [
            skill for skill in core_skills
            if not any(skill in group for group in core_alternative_groups)
        ]
        core_matched_units = [
            skill for skill in core_units
            if skill in resume_skill_set
        ]

        for group in core_alternative_groups:
            if any(skill in resume_skill_set for skill in group):
                core_matched_units.append(" | ".join(group))

        total_core_units = len(core_units) + len(core_alternative_groups)
        core_coverage = (
            len(core_matched_units) / total_core_units * 100
            if total_core_units else 0.0
        )

        # Supporting skills include normal supporting skills and alternatives.
        supporting_skills = [
            skill for skill in required_skills
            if skill not in core_skills
            and skill not in alternative_members
        ]

        matched_supporting = [
            skill for skill in supporting_skills
            if skill in resume_skill_set
        ]

        supporting_total = (
            len(supporting_skills) + len(alternative_groups)
        )
        matched_alternative_group_count = sum(
            1 for group in alternative_groups
            if any(skill in resume_skill_set for skill in group)
        )

        supporting_matched = (
            len(matched_supporting) + matched_alternative_group_count
        )

        supporting_coverage = (
            supporting_matched / supporting_total * 100
            if supporting_total else 0.0
        )

        # TF-IDF adds a text-similarity component to skill coverage.
        job_text = " ".join(required_skills)
        similarity = 0.0

        if resume_text.strip() and job_text.strip():
            try:
                vectorizer = TfidfVectorizer()
                tfidf_matrix = vectorizer.fit_transform(
                    [resume_text, job_text]
                )
                similarity = (
                    cosine_similarity(
                        tfidf_matrix[0:1],
                        tfidf_matrix[1:2]
                    )[0][0] * 100
                )
            except ValueError:
                similarity = 0.0

        # Final score: 60% core coverage, 25% supporting coverage,
        # and 15% TF-IDF similarity.
        match_percentage = (
            core_coverage * 0.60
            + supporting_coverage * 0.25
            + similarity * 0.15
        )

        results.append({
            "job_role": job_role,
            "match_percentage": round(float(match_percentage), 2),
            "matched_skills": list(dict.fromkeys(matched_skills)),
            "missing_skills": list(dict.fromkeys(missing_skills)),
            "matched_core_skills": matched_core_skills,
            "missing_core_skills": missing_core_skills,
            "core_coverage": round(core_coverage, 2),
            "supporting_coverage": round(supporting_coverage, 2),
            "tfidf_similarity": round(float(similarity), 2)
        })

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return results
