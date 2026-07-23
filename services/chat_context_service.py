from database import get_candidate_context


class ChatContextService:

    @staticmethod
    def build_context():
        return get_candidate_context()