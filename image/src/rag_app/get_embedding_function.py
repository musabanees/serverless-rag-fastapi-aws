import os
from langchain_openai import OpenAIEmbeddings

def get_embedding_function():
    embedding_model = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
    return OpenAIEmbeddings(model=embedding_model)