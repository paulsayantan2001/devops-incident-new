from typing import List, Dict, Any, Optional
from langchain_chroma import Chroma
from vectorstore.vectorstore_base import VectorStoreBase
from config.settings import CHROMA_PERSIST_DIR, CHROMA_COLLECTION, MAX_RETRIEVED_DOCS


class ChromaStore(VectorStoreBase):
    """
    ChromaDB vector store implementation.
    To swap to another DB: create a new class inheriting VectorStoreBase
    and update vectorstore_factory.py.
    """

    def __init__(self, embedder):
        self.embedder = embedder
        self._store = Chroma(
            collection_name=CHROMA_COLLECTION,
            embedding_function=embedder,
            persist_directory=CHROMA_PERSIST_DIR,
        )
        print(f"[ChromaStore] Initialized collection '{CHROMA_COLLECTION}' at '{CHROMA_PERSIST_DIR}'")

    def store(self, texts: List[str], metadatas: Optional[List[Dict]] = None) -> None:
        metadatas = metadatas or [{}] * len(texts)
        self._store.add_texts(texts=texts, metadatas=metadatas)
        print(f"[ChromaStore] Stored {len(texts)} document(s).")

    def similarity_search(self, query: str, k: int = None) -> List[Any]:
        k = k or MAX_RETRIEVED_DOCS
        return self._store.similarity_search(query, k=k)

    def get_retriever(self, k: int = None):
        k = k or MAX_RETRIEVED_DOCS
        return self._store.as_retriever(search_kwargs={"k": k})
