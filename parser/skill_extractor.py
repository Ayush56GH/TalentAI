"""
Skill Extraction Module
"""

import re

# Dictionary of supported skills
SKILLS = [
    "python",
    "java",
    "c++",
    "c",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "azure",
    "azure sql",
    "azure data factory",
    "aws",
    "docker",
    "kubernetes",
    "git",
    "flask",
    "fastapi",
    "django",
    "spark",
    "hadoop",
    "power bi",
    "tableau",
    "excel",
    "pandas",
    "numpy",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "scikit-learn",
    "javascript",
    "html",
    "css",
    "react",
    "node.js",
    "etl"
]


class SkillExtractor:

    @staticmethod
    def extract(text: str):

        text = text.lower()

        found_skills = set()

        for skill in SKILLS:

            pattern = r"\b" + re.escape(skill) + r"\b"

            if re.search(pattern, text):
                found_skills.add(skill)

        return sorted(found_skills)