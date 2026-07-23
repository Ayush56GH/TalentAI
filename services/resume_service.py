"""
Resume Processing Service

Responsible for:
- PDF Extraction
- Cleaning
- Resume Parsing
"""

from parser.pdf_parser import PDFParser
from parser.text_cleaner import TextCleaner
from parser.resume_parser import ResumeParser


class ResumeService:

    @staticmethod
    def process_resume(pdf_path: str):

        # Step 1
        raw_text = PDFParser.extract_text(pdf_path)

        # Step 2
        clean_text = TextCleaner.clean(raw_text)

        # Step 3
        candidate = ResumeParser.parse(clean_text)

        # Store cleaned text
        candidate["parsed_text"] = clean_text

        return candidate