# app/services/chroma_service.py

import chromadb
from chromadb.utils import embedding_functions


class ChromaService:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.embedding_function = (
            embedding_functions.OpenAIEmbeddingFunction(
                api_key="YOUR_OPENAI_API_KEY",
                model_name="text-embedding-3-small"
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="enterprise_docs",
            embedding_function=self.embedding_function
        )

    def add_documents(
        self,
        documents: list[str],
        ids: list[str],
        metadatas: list[dict] | None = None
    ):

        self.collection.add(
            documents=documents,
            ids=ids,
            metadatas=metadatas
        )

    def search(
        self,
        query: str,
        n_results: int = 5
    ):

        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

        return results