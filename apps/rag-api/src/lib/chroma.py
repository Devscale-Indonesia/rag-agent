from pathlib import Path

import chromadb

CHROMA_PATH = str(Path(__file__).resolve().parent.parent.parent / "chroma_data")

chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)


def get_collection():
    return chroma_client.get_or_create_collection("documents")
