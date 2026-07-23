import re


class EducationExtractor:

    @staticmethod
    def extract(text):

        degree = None

        university = None

        degree_pattern = re.search(

            r"(Bachelor|Master|B\.?S\.?|M\.?S\.?|BTech|MTech|MBA).*",

            text,

            re.IGNORECASE

        )

        if degree_pattern:
            degree = degree_pattern.group().strip()

        university_pattern = re.search(

            r"University.*",

            text,

            re.IGNORECASE

        )

        if university_pattern:
            university = university_pattern.group().strip()

        return {

            "degree": degree,

            "university": university

        }