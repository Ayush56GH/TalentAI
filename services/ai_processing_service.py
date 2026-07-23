"""
AI Processing Service
"""

from parser.pdf_parser import PDFParser
from database import get_candidate_by_id
from services.blob_downlaod_service import BlobDownloadService
from ai.text_chunker import TextChunker


class AIProcessingService:

    @staticmethod
    def process(candidate_id):

        candidate = get_candidate_by_id(candidate_id)

        if candidate is None:
            return {
                "success": False,
                "message": "Candidate not found"
            }

        print(candidate)

        # Replace "FileName" with your actual SQL column name
        blob_name = candidate["ResumeFILENAME"]

        local_pdf = BlobDownloadService.download(blob_name)

        resume_text = PDFParser.extract_text(local_pdf)

        chunks = TextChunker.chunk_text(resume_text)
        AzureSearchService.upload_chunks(
            candidate,
            chunks
        )

        print("=" * 50)
        print(f"Total Chunks: {len(chunks)}")
        print("=" * 50)


        for i, chunk in enumerate(chunks):
            print(f"\nChunk {i + 1}")
            print(chunk[:200])

        AzureSearchService.upload_chunks(
            candidate,
            chunks
        )

        print("✅ Resume uploaded to Azure AI Search")

        # Upload all chunks to Azure AI Search
        AzureSearchService.upload_chunks(
            candidate,
            chunks
        )

        print("✅ Resume uploaded to Azure AI Search")

        # Upload all chunks to Azure AI Search
        AzureSearchService.upload_chunks(
            candidate,
            chunks
        )

        print("✅ Resume uploaded to Azure AI Search")

        return {
            "success": True,
            "candidate": candidate["FullName"],
            "chunks_uploaded": len(chunks)
        }