"""
Text Cleaning Module

Responsible for:
- Removing extra whitespace
- Normalizing line breaks
- Removing unnecessary characters
- Preparing resume text for parsing
"""

import re


class TextCleaner:

    @staticmethod
    def clean(text: str) -> str:
        """
        Clean extracted resume text.

        Args:
            text (str): Raw extracted text.

        Returns:
            str: Cleaned text.
        """

        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        # Replace tabs with spaces
        text = text.replace("\t", " ")

        # Remove multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Remove excessive blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        # Remove leading/trailing whitespace
        text = text.strip()

        return text