# rag/pdf_processor.py
# Handles PDF reading and splitting into chunks

import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract all text from an uploaded PDF file.
    pdf_file: the file object from Streamlit's file_uploader
    """
    try:
        reader = PdfReader(pdf_file)
        full_text = ""

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                full_text += f"\n[Page {page_num + 1}]\n{text}"

        if not full_text.strip():
            return None

        return full_text

    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return None


def split_text_into_chunks(text: str) -> list:
    """
    Split large text into smaller overlapping chunks.

    Why overlap? If an answer spans two chunks, the overlap
    ensures we don't miss it. This is a key RAG best practice.

    chunk_size=500: each chunk is ~500 characters
    chunk_overlap=50: chunks share 50 characters with neighbors
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", ".", "!", "?", " "]
    )

    chunks = splitter.split_text(text)
    return chunks


def process_pdf(pdf_file) -> list:
    """
    Full pipeline: PDF file → list of text chunks
    This is what the UI calls when a PDF is uploaded.
    """
    # Step 1: Extract text
    with st.spinner("Reading PDF..."):
        text = extract_text_from_pdf(pdf_file)

    if not text:
        st.error("Could not extract text from PDF. Try a different file.")
        return []

    # Step 2: Split into chunks
    with st.spinner("Processing document..."):
        chunks = split_text_into_chunks(text)

    st.success(f"PDF processed! {len(chunks)} text chunks ready.")
    return chunks