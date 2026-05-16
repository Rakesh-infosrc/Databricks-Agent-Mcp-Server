from databricks.vector_search.client import VectorSearchClient

def create_endpoint(config):

    client = VectorSearchClient()

    client.create_endpoint(
        name=config.ENDPOINT_NAME,
        endpoint_type=config.ENDPOINT_TYPE
    )

    print(f"Endpoint created: {config.ENDPOINT_NAME}")