from typing import List

from pydantic import BaseModel
from weaviate.collections.classes.config import DataType

PYDANTIC_TO_WEAVIATE_MAPPING = {
    "str": DataType.TEXT,
    "float": DataType.NUMBER,
    "int": DataType.INT,
    "bool": DataType.BOOL,
    "date": DataType.DATE,
    "bytes": DataType.BLOB,
}


class SQLMetadata(BaseModel):
    description: str
    query: str
    layer: str


class Table(BaseModel):
    name: str
    columns: List[str]
    schema: str
    database: str
