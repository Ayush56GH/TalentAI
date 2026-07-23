from pathlib import Path
from azure.storage.blob import BlobServiceClient

from config import (
    AZURE_STORAGE_CONNECTION_STRING,
    AZURE_CONTAINER_NAME
)

blob_service_client = BlobServiceClient.from_connection_string(
    AZURE_STORAGE_CONNECTION_STRING
)

container_client = blob_service_client.get_container_client(
    AZURE_CONTAINER_NAME
)


def upload_resume_to_blob(local_file_path: str, blob_name: str) -> str:
    """
    Upload a local file to Azure Blob Storage.

    Args:
        local_file_path: Path to the local file.
        blob_name: Name to use in Blob Storage.

    Returns:
        URL of the uploaded blob.
    """

    blob_client = container_client.get_blob_client(blob_name)

    with open(local_file_path, "rb") as data:
        blob_client.upload_blob(
            data,
            overwrite=True
        )

    return blob_client.url