# core/model_loader.py
import os
from groq import Groq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()  # Loads your .env file

@st.cache_resource(show_spinner="Connecting to NovaMind AI...")
def load_model():
    """Initialize Groq client — much lighter than loading a local model!"""
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found! Check your .env file.")

    client = Groq(api_key=api_key)
    print("Groq client initialized successfully!")
    return client