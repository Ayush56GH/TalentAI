"""
Resume Parser

Extracts structured information from cleaned resume text.
"""

import re

from parser.skill_extractor import SkillExtractor
from parser.experience_extractor import ExperienceExtractor
from parser.education_extractor import EducationExtractor
from parser.certification_extractor import CertificationExtractor
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

PHONE_PATTERN = (
    r"(?:\+\d{1,3}[\s-]?)?"
    r"(?:\(?\d{2,5}\)?[\s-]?)?"
    r"\d{3,5}[\s-]?\d{4,6}"
)

class ResumeParser:


    @staticmethod
    def extract_email(text: str):

        match = re.search(EMAIL_PATTERN, text)

        if match:
            return match.group()

        return None

    @staticmethod
    def extract_phone(text: str):

        match = re.search(PHONE_PATTERN, text)

        if match:
            phone = match.group()

            # Remove newlines and extra spaces
            phone = " ".join(phone.split())

            return phone

        return None

    @staticmethod
    def extract_name(text: str):
        """
        Basic version.

        Assumption:
        First non-empty line = candidate name.
        """

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            # Skip obvious headings
            if "resume" in line.lower():
                continue

            if "curriculum vitae" in line.lower():
                continue

            return line

        return None

    @staticmethod
    def parse(text: str):

        experience = ExperienceExtractor.extract(text)

        education = EducationExtractor.extract(text)

        certifications = CertificationExtractor.extract(text)

        return {
            "name": ResumeParser.extract_name(text),
            "email": ResumeParser.extract_email(text),
            "phone": ResumeParser.extract_phone(text),

            "skills": SkillExtractor.extract(text),

            "experience": experience,

            "education": education,

            "certifications": certifications
        }