import os
import time
from dotenv import load_dotenv
from databricks.vector_search.client import VectorSearchClient

# Load .env variables
load_dotenv()

# Create Databricks client
client = VectorSearchClient(
    workspace_url=os.getenv("DATABRICKS_HOST"),
    personal_access_token=os.getenv("DATABRICKS_TOKEN")
)

# Configuration
INDEX_NAME = "ad_context_iq.dev.ad_database_vs_index_raki"
ENDPOINT_NAME = "vs_endpoint_raki"

# Delete Vector Search Index
try:
    print(f"Deleting Vector Index: {INDEX_NAME}")

    client.delete_index(INDEX_NAME)

    print("Vector Index deletion initiated successfully")

except Exception as e:
    print(f"Failed to delete Vector Index: {e}")

# Wait Before Endpoint Delete
print("Waiting 60 seconds before deleting endpoint...")
time.sleep(60)

# Delete Endpoint
try:
    print(f"Deleting Endpoint: {ENDPOINT_NAME}")

    client.delete_endpoint(ENDPOINT_NAME)

    print("Endpoint deleted successfully")

except Exception as e:
    print(f"Failed to delete Endpoint: {e}")

print("Cleanup process completed")