import os
from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    load_index_from_storage,
)
import config


def load_or_build_index() -> VectorStoreIndex:
    if os.path.exists(config.PERSIST_DIR) and os.listdir(config.PERSIST_DIR):
        storage_context = StorageContext.from_defaults(persist_dir=config.PERSIST_DIR)
        return load_index_from_storage(storage_context)

    if not os.path.exists(config.DATA_DIR):
        raise FileNotFoundError(f"Data directory not found: {config.DATA_DIR}")

    documents = SimpleDirectoryReader(config.DATA_DIR).load_data()
    index     = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=config.PERSIST_DIR)
    return index
