# sql-query-generator

start weaviate instance

```docker compose up```


export open AI key
```export OPEN_API_KEY=''```


setup python env

```
python -m venv venv
source ven/bin/activate
pip install poetry
poetry install
```


Run load of the data.

```python sql_generator/load.py```


Run generator.

```puthon sql_generator/process.py```