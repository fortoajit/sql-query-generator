from sql_generator.connection import get_db_connection
from sql_generator.model import SQLMetadata

client = get_db_connection()
SQLMetadata = client.collections.get(SQLMetadata.__name__)

query = "Write a query to all insurances details for a shipment S123"

response = SQLMetadata.generate.near_text(
    query=query,
    limit=1,
    single_prompt=f"""
        Here are some sample queries {query}
        now, {query} 
        Give only one sql query  as response. 
    """,
)

for index, response_obj in enumerate(response.objects, start=1):
    print(
        f"""
    ========================
    Response {index}:
    {response_obj.properties}\n
    {response_obj.generated}
    ========================
    """
    )