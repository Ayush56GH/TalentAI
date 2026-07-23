from services.azure_search_service import AzureSearchService

results = AzureSearchService.search_by_vector(
    "Does the candidate know Azure?"
)

print(results)