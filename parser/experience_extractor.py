import re


class ExperienceExtractor:

    @staticmethod
    def extract(text: str):

        experience = {
            "total_years": None,
            "companies": []
        }

        # Match:
        # 5 years
        # 5+ years
        # 3 yrs

        match = re.search(
            r'(\d+)\+?\s*(?:years?|yrs?)',
            text,
            re.IGNORECASE
        )

        if match:
            experience["total_years"] = int(match.group(1))

        company_pattern = re.compile(
            r'[-–]\s*(.*?)\s*\((.*?)\)'
        )

        companies = []

        for company in company_pattern.findall(text):

            companies.append(company[0].strip())

        experience["companies"] = companies

        return experience