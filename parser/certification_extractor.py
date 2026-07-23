import re


class CertificationExtractor:

    @staticmethod
    def extract(text):

        certifications = []

        patterns = [

            r'AZ-\d+',

            r'DP-\d+',

            r'AI-\d+',

            r'AWS',

            r'Google Cloud'

        ]

        for pattern in patterns:

            certifications.extend(

                re.findall(

                    pattern,

                    text,

                    re.IGNORECASE

                )

            )

        return sorted(

            list(set(certifications))

        )