from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


class EmbeddingService:

    @staticmethod
    def embed(text):

        vector = model.encode(text)

        return vector.tolist()