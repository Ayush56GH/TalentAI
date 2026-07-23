"""
PDF Text Extraction Module

Responsible for:
- Reading PDF resumes
- Extracting plain text
- Returning text for downstream processing

Author: TalentAI
"""

from pathlib import Path
import fitz


class PDFParser:
    """
    Extracts text from PDF resumes.
    """

    @staticmethod
    def extract_text(pdf_path: str) -> str:
        """
        Extract text from a PDF file.

        Args:
            pdf_path (str): Path to the PDF.

        Returns:
            str: Extracted text.
        """

        from pathlib import Path

        BASE_DIR = Path(__file__).resolve().parent.parent

        pdf_path = BASE_DIR / pdf_path

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        text = []

        try:
            with fitz.open(pdf_path) as document:

                for page in document:
                    page_text = page.get_text("text")

                    if page_text:
                        text.append(page_text)

            return "\n".join(text)

        except Exception as e:
            raise RuntimeError(f"Unable to parse PDF: {e}")