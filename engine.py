from llama_index.core import Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.postprocessor.cohere_rerank import CohereRerank
from llama_index.core.chat_engine.types import BaseChatEngine

import config
from indexer import load_or_build_index


def configure_settings() -> None:
    Settings.llm         = Groq(model=config.LLM_MODEL, api_key=config.GROQ_API_KEY)
    Settings.embed_model = HuggingFaceEmbedding(model_name=config.EMBED_MODEL)
    Settings.node_parser = SentenceSplitter(
        chunk_size    = config.CHUNK_SIZE,
        chunk_overlap = config.CHUNK_OVERLAP,
    )


def build_chat_engine(top_k: int) -> BaseChatEngine:
    index    = load_or_build_index()
    reranker = CohereRerank(api_key=config.COHERE_API_KEY, top_n=config.RERANK_TOP_N)

    return index.as_chat_engine(
        chat_mode           = "condense_plus_context",
        similarity_top_k    = top_k,
        node_postprocessors = [reranker],
        system_prompt       = config.SYSTEM_PROMPT,
    )
