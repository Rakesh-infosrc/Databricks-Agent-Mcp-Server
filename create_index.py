from databricks.vector_search.client import VectorSearchClient

def create_index(config):

    client = VectorSearchClient()

    client.create_delta_sync_index(
        endpoint_name=config.ENDPOINT_NAME,
        index_name=config.INDEX_NAME,
        source_table_name=config.SOURCE_TABLE,
        pipeline_type=config.PIPELINE_TYPE,
        primary_key=config.PRIMARY_KEY,
        embedding_dimension=config.EMBEDDING_DIMENSION,
        embedding_vector_column=config.EMBEDDING_VECTOR_COLUMN
    )

    print(f"Index created: {config.INDEX_NAME}")