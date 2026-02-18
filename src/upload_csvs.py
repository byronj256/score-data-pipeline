# upload_csvs.py
import os
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
BLOB_CONTAINER = os.getenv("BLOB_CONTAINER")

# CSVs to upload
CSV_FILES = ["data/songs.csv", "data/players.csv", "data/scores_clean.csv"]

# Connect to Azure Blob Storage
blob_service = BlobServiceClient.from_connection_string(STORAGE_CONNECTION_STRING)
container_client = blob_service.get_container_client(BLOB_CONTAINER)

# Upload CSVs
for csv_path in CSV_FILES:
    blob_name = os.path.basename(csv_path)
    print(f"Uploading {blob_name}...")
    with open(csv_path, "rb") as data:
        container_client.upload_blob(name=blob_name, data=data, overwrite=True)
    print(f"{blob_name} uploaded successfully.")

print("All CSVs uploaded!")
