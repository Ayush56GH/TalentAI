"""
Job Description Parser

Extracts structured information from Job Description text.
"""

from parser.skill_extractor import SkillExtractor


class JDParser:

    @staticmethod
    def parse(text: str):

        skills = SkillExtractor.extract(text)

        return {

            "skills": skills,

            "parsed_text": text

        }