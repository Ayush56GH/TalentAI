from services.azure_search_service import AzureSearchService


class AzureSearchRetriever:

    @staticmethod
    def retrieve(query):

        results = AzureSearchService.search(query)

        context = []

        for doc in results:
            context.append(doc["chunk"])

        return "\n\n".join(context)