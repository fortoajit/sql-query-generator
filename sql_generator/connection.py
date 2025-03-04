import atexit
import os

import weaviate
import weaviate.classes.config as wc

from sql_generator.model import PYDANTIC_TO_WEAVIATE_MAPPING


def get_db_connection():
    headers = {"X-OpenAI-Api-Key": os.getenv("OPEN_API_KEY")}
    client = weaviate.connect_to_local(skip_init_checks=True, headers=headers)
    atexit.register(close_connection, client)
    return client


def close_connection(client):
    if client is not None:
        client.close()


def create_collection(
    client,
    model,
    vectorised_columns: list = None,
    generative_config: dict = None,
):
    properties = []
    for column in model.__annotations__.items():
        field_name, field_type = column
        weaviate_data_type = PYDANTIC_TO_WEAVIATE_MAPPING[field_type.__name__]
        properties.append(wc.Property(name=field_name, data_type=weaviate_data_type))

    vectorizer_config = []
    if vectorised_columns:
        for column in vectorised_columns:
            vectorizer_config.append(
                wc.Configure.NamedVectors.text2vec_openai(
                    name=column, source_properties=[column]
                )
            )
    client.collections.create(
        name=model.__name__,
        properties=properties,
        vectorizer_config=vectorizer_config
        or wc.Configure.Vectorizer.text2vec_openai(),
        generative_config=generative_config or wc.Configure.Generative.openai(),
    )
