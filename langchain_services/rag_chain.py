from langchain. import RetrievalQA
from ai.llm_provider import LLMProvider
from langchain_services.ai_search_retriever import AzureSearchRetriever


class RAGChain:

    @staticmethod
    def get_chain():

        llm = LLMProvider.get_llm()

        retriever = AzureSearchRetriever.get_retriever()

        chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            chain_type="stuff",
            return_source_documents=True
        )

        return chain