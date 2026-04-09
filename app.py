# app.py
import streamlit as st
from core.chatbot import NovaMindChatbot
from rag.pdf_processor import process_pdf
from rag.vector_store import build_vector_store
from utils.helpers import sanitize_input, is_valid_input

st.set_page_config(
    page_title="NovaMind AI",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .user-message {
        background-color: #2b313e;
        color: white;
        padding: 12px 16px;
        border-radius: 18px 18px 4px 18px;
        margin: 8px 0;
        margin-left: 20%;
        text-align: right;
        word-wrap: break-word;
    }
    .bot-message {
        background-color: #f0f2f6;
        color: #1a1a1a;
        padding: 12px 16px;
        border-radius: 18px 18px 18px 4px;
        margin: 8px 0;
        margin-right: 20%;
        word-wrap: break-word;
    }
    .sender-label {
        font-size: 11px;
        color: #888;
        margin: 4px 8px;
    }
    .pdf-badge {
        background-color: #1a7f37;
        color: white;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ── Initialize Session State ────────────────────────────────────
if "chatbot" not in st.session_state:
    st.session_state.chatbot = NovaMindChatbot()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_loaded" not in st.session_state:
    st.session_state.pdf_loaded = False
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = ""

# ── Sidebar ─────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/bot.png", width=60)
    st.title("NovaMind AI")
    st.caption("Powered by Llama 3 via Groq")
    st.divider()

    # PDF Upload Section
    st.subheader("📄 Document Q&A")
    st.caption("Upload a PDF to ask questions about it")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload any PDF — NovaMind will read it and answer your questions"
    )

    if uploaded_file:
        if not st.session_state.pdf_loaded or \
           st.session_state.pdf_name != uploaded_file.name:

            # Process the PDF
            chunks = process_pdf(uploaded_file)

            if chunks:
                # Build vector store
                index, chunks, emb_model = build_vector_store(chunks)

                # Give chatbot the PDF context
                st.session_state.chatbot.set_pdf_context(
                    chunks, index, emb_model
                )
                st.session_state.pdf_loaded = True
                st.session_state.pdf_name = uploaded_file.name

        # Show PDF badge
        st.markdown(
            f"<span class='pdf-badge'>📄 {uploaded_file.name}</span>",
            unsafe_allow_html=True
        )
        st.caption(f"Ask questions about this document!")

        # Remove PDF button
        if st.button("❌ Remove PDF", use_container_width=True):
            st.session_state.chatbot.clear_pdf_context()
            st.session_state.pdf_loaded = False
            st.session_state.pdf_name = ""
            st.rerun()

    st.divider()
    st.metric("Messages", len(st.session_state.messages))
    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chatbot.clear_memory()
        st.rerun()

    st.divider()
    st.caption("💡 Tip: Upload a PDF and ask questions about it!")
    st.caption("🔒 Powered by Groq — fast & free!")

# ── Main Chat Area ──────────────────────────────────────────────
st.title("🤖 NovaMind")

# Show PDF indicator in main area
if st.session_state.pdf_loaded:
    st.caption(f"📄 Document mode — asking about: **{st.session_state.pdf_name}**")
else:
    st.caption("Your intelligent AI assistant — ask me anything!")

st.divider()

# Display messages
if not st.session_state.messages:
    welcome = (
        "👋 Hi! I'm <strong>NovaMind</strong>, your AI assistant.<br><br>"
        "I can answer any question, help with coding, explain concepts, "
        "and more!<br><br>"
        "📄 You can also <strong>upload a PDF</strong> in the sidebar "
        "and ask me questions about it!"
    )
    st.markdown(
        f"<div class='bot-message'>{welcome}</div>",
        unsafe_allow_html=True
    )
else:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(
                f"<div class='sender-label' style='text-align:right'>You</div>"
                f"<div class='user-message'>{msg['content']}</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div class='sender-label'>🤖 NovaMind</div>"
                f"<div class='bot-message'>{msg['content']}</div>",
                unsafe_allow_html=True
            )

# ── Input Area ──────────────────────────────────────────────────
st.divider()
col1, col2 = st.columns([5, 1])

with col1:
    placeholder = (
        f"Ask about {st.session_state.pdf_name}..."
        if st.session_state.pdf_loaded
        else "Ask NovaMind anything..."
    )
    user_input = st.text_input(
        label="Message",
        placeholder=placeholder,
        label_visibility="collapsed",
        key="user_input"
    )

with col2:
    send_clicked = st.button("Send 🚀", use_container_width=True)

# ── Handle Sending ──────────────────────────────────────────────
if send_clicked and is_valid_input(user_input):
    clean_input = sanitize_input(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": clean_input
    })

    with st.spinner("NovaMind is thinking..."):
        response = st.session_state.chatbot.generate_response(clean_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()