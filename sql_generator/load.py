from typing import List

from weaviate.util import generate_uuid5

from sql_generator.connection import get_db_connection, create_collection
from sql_generator.model import SQLMetadata

client = get_db_connection()

queries: List[SQLMetadata] = [
    SQLMetadata(
        description="Show all shipments from last month",
        query="SELECT * FROM sem__common.shipments WHERE date >= NOW() - INTERVAL '1 month';",
        layer="semantic",
    ),
    SQLMetadata(
        description="Get total number of shipments",
        query="SELECT count(1) as total_shipments FROM sem__common.shipments;",
        layer="semantic",
    ),
    SQLMetadata(
        description="Show all shipments having insurances",
        query="SELECT count(1) as total_shipments FROM sem__finance_insurance.insurance_shipments;",
        layer="semantic",
    ),
]

collection_name = SQLMetadata.__name__
if client.collections.exists(collection_name):
    client.collections.delete(collection_name)
create_collection(client, model=SQLMetadata, vectorised_columns=["description"])
sql_query_collection = client.collections.get(collection_name)

with sql_query_collection.batch.dynamic() as batch:
    for query in queries:
        batch.add_object(
            properties=query.model_dump(), uuid=generate_uuid5(query.description)
        )

if len(sql_query_collection.batch.failed_objects) > 0:
    print(f"Failed to import {len(sql_query_collection.batch.failed_objects)} objects")
