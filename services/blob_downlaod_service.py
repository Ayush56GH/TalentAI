import os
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


class BlobDownloadService:

    @staticmethod
    def download(blob_name, download_folder="downloads"):

        os.makedirs(download_folder, exist_ok=True)

        local_path = os.path.join(
            download_folder,
            blob_name
        )

        blob_client = container_client.get_blob_client(blob_name)

        with open(local_path, "wb") as file:

            data = blob_client.download_blob()

            file.write(data.readall())

        return local_path