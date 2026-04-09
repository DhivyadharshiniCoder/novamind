# rag/vector_store.py
# Builds and searches a FAISS vector index from text chunks

import streamlit as st
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Small but effective embedding model — only 90MB
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

@st.cache_resource(show_spinner="Loading embedding model...")
def load_embedding_model():
    """Load sentence transformer for converting text to vectors."""
    return SentenceTransformer(EMBEDDING_MODEL)


def build_vector_store(chunks: list) -> tuple:
    """
    Convert text chunks to vectors and store in FAISS index.

    What is a vector? A list of numbers that represents
    the meaning of text. Similar meanings = similar numbers.
    FAISS lets us search millions of vectors in milliseconds.

    Returns: (faiss_index, chunks, embedding_model)
    """
    model = load_embedding_model()

    with st.spinner("Building vector index..."):
        # Convert all chunks to vectors
        embeddings = model.encode(chunks, show_progress_bar=False)
        embeddings = np.array(embeddings, dtype=np.float32)

        # Build FAISS index
        dimension = embeddings.shape[1]  # Vector size (384 for MiniLM)
        index = faiss.IndexFlatL2(dimension)  # L2 = Euclidean distance
        index.add(embeddings)

    return index, chunks, model


def search_similar_chunks(query: str, index, chunks: list,
                          model, top_k: int = 3) -> list:
    """
    Find the most relevant chunks for a user's question.

    top_k=3: return the 3 most relevant chunks.
    These get sent to Groq as context for answering.
    """
    # Convert query to vector
    query_vector = model.encode([query])
    query_vector = np.array(query_vector, dtype=np.float32)

    # Search FAISS for nearest neighbors
    distances, indices = index.search(query_vector, top_k)

    # Return the actual text chunks
    relevant_chunks = []
    for idx in indices[0]:
        if idx < len(chunks):
            relevant_chunks.append(chunks[idx])

    return relevant_chunks