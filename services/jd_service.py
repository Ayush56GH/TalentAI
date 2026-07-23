"""
Job Description Processing Service

Responsible for:
- PDF Extraction
- Text Cleaning
- Job Description Parsing
"""

from parser.pdf_parser import PDFParser
from parser.text_cleaner import TextCleaner
from parser.jd_parser import JDParser


class JDService:

    @staticmethod
    def process_jd(pdf_path: str):

        # Step 1 - Extract text
        raw_text = PDFParser.extract_text(pdf_path)

        # Step 2 - Clean text
        clean_text = TextCleaner.clean(raw_text)

        # Step 3 - Parse JD
        jd = JDParser.parse(clean_text)

        # Save cleaned text
        jd["parsed_text"] = clean_text

        return jd