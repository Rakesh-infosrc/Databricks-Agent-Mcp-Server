import os
from dotenv import load_dotenv
load_dotenv()

# Databricks Connection
DATABRICKS_HOST = os.getenv("DATABRICKS_HOST")
DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN")

# Environment
ENVIRONMENT = "dev"

# Endpoint
ENDPOINT_NAME = "vs_endpoint_raki"

# Catalog Details
CATALOG_NAME = "ad_context_iq"
SCHEMA_NAME = "dev"

# Source Table
SOURCE_TABLE = "ad_context_iq.dev.ad_database"

# Vector Index
INDEX_NAME = "ad_context_iq.dev.ad_database_vs_index_raki"

# Primary Key
PRIMARY_KEY = "ad_id"

# Embedding
EMBEDDING_VECTOR_COLUMN = "ad_embedding"
EMBEDDING_DIMENSION = 1024

# Sync
PIPELINE_TYPE = "TRIGGERED"

# Endpoint Type
ENDPOINT_TYPE = "STANDARD"