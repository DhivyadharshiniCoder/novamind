<div align="center">



\# 🤖 NovaMind AI

\### An Intelligent Conversational AI with Document Intelligence



\[!\[Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge\&logo=python)](https://python.org)

\[!\[Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?style=for-the-badge\&logo=streamlit)](https://streamlit.io)

\[!\[Groq](https://img.shields.io/badge/Groq-Llama3-orange?style=for-the-badge)](https://groq.com)

\[!\[FAISS](https://img.shields.io/badge/FAISS-Vector\_Search-green?style=for-the-badge)](https://faiss.ai)

\[!\[License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)



\*A production-quality AI chatbot with RAG-powered PDF document intelligence\*



</div>



\---



\## 📌 Overview



\*\*NovaMind\*\* is a full-stack AI chatbot application that combines the power of 

\*\*Llama 3\*\* (via Groq API) with \*\*Retrieval-Augmented Generation (RAG)\*\* to deliver 

intelligent conversations and accurate document-based Q\&A.



Unlike simple chatbots, NovaMind can \*\*read your documents\*\* and answer questions 

directly from their content — the same technology used in enterprise AI products.



\---



\## ✨ Features



| Feature | Description |

|---------|-------------|

| 🧠 \*\*Smart Conversations\*\* | Powered by Llama 3 70B via Groq — GPT-4 level quality |

| 💬 \*\*Context Memory\*\* | Remembers the last 10 exchanges for natural conversation |

| 📄 \*\*PDF Document Q\&A\*\* | Upload any PDF and ask questions about its content |

| 🔍 \*\*RAG Pipeline\*\* | FAISS vector search retrieves the most relevant document chunks |

| 🎨 \*\*Clean Chat UI\*\* | ChatGPT-style interface built with Streamlit |

| ⚡ \*\*Fast Responses\*\* | Groq's LPU inference delivers sub-second response times |

| 🔒 \*\*Privacy First\*\* | Runs locally — your documents never leave your machine |

| 🆓 \*\*100% Free\*\* | Uses Groq's free tier — no credit card required |



\---



\## 🏗️ Architecture

User Input

│

▼

Streamlit UI (app.py)

│

├── General Chat ──────────────────► Groq API (Llama 3)

│                                         │

└── PDF Mode                              ▼

│                              AI Response

▼

PDF Processor (PyPDF2)

│

▼

Text Chunker (LangChain)

│

▼

FAISS Vector Store

│

▼

Semantic Search

│

▼

Relevant Chunks ──────────────────► Groq API (Llama 3)

│

▼

Accurate Answer



\---



\## 🛠️ Tech Stack



| Layer | Technology | Purpose |

|-------|-----------|---------|

| \*\*Frontend\*\* | Streamlit | Chat UI, file upload |

| \*\*AI Model\*\* | Llama 3 70B (Groq) | Language understanding \& generation |

| \*\*Embeddings\*\* | all-MiniLM-L6-v2 | Convert text to vectors |

| \*\*Vector DB\*\* | FAISS | Fast similarity search |

| \*\*PDF Processing\*\* | PyPDF2 | Extract text from PDFs |

| \*\*Text Splitting\*\* | LangChain | Chunk documents intelligently |

| \*\*Memory\*\* | Custom Python | Conversation history management |



\---



\## 📁 Project Structure

novamind/

│

├── app.py                  # Main Streamlit application

├── requirements.txt        # Project dependencies

├── .env                    # API keys (not committed to Git)

├── .gitignore

├── README.md

│

├── core/

│   ├── chatbot.py          # Core chatbot logic \& RAG integration

│   ├── memory.py           # Conversation history manager

│   └── model\_loader.py     # Groq API client initialization

│

├── rag/

│   ├── pdf\_processor.py    # PDF text extraction \& chunking

│   └── vector\_store.py     # FAISS index: build \& search

│

└── utils/

└── helpers.py          # Input validation \& utilities



\---



\## 🚀 Getting Started



\### Prerequisites

\- Python 3.9+

\- Groq API key (free at \[console.groq.com](https://console.groq.com))



\### Installation



\*\*1. Clone the repository\*\*

```bash

git clone https://github.com/DhivyadharshiniCoder/novamind.git

cd novamind

```



\*\*2. Create virtual environment\*\*

```bash

python -m venv venv



\# Windows

venv\\Scripts\\activate



\# Mac/Linux

source venv/bin/activate

```



\*\*3. Install dependencies\*\*

```bash

pip install -r requirements.txt

```



\*\*4. Set up environment variables\*\*

```bash

\# Create .env file

echo GROQ\_API\_KEY=your\_groq\_api\_key\_here > .env

```



\*\*5. Run the app\*\*

```bash

streamlit run app.py

```



Open your browser at `http://localhost:8501` 🎉



\---



\## 💡 How to Use



\### General Chat

Simply type any question and NovaMind will respond intelligently.

NovaMind remembers your conversation for context-aware replies.



\### PDF Document Q\&A

1\. Click \*\*"Choose a PDF file"\*\* in the sidebar

2\. Upload any PDF document

3\. Ask questions about the document's content

4\. NovaMind retrieves relevant sections and answers accurately



\---



\## 🧠 How RAG Works



PDF Upload    → Extract all text using PyPDF2

Text Chunking → Split into 500-character overlapping chunks

Vectorization → Convert chunks to embeddings (all-MiniLM-L6-v2)

Indexing      → Store vectors in FAISS for fast search

Query         → Convert question to vector

Retrieval     → Find top-3 most similar chunks

Generation    → Send chunks + question to Llama 3 → Get answer





\---



\## 📊 Performance



| Metric | Value |

|--------|-------|

| Response time | < 2 seconds |

| Max PDF size | \~50 pages (recommended) |

| Context memory | Last 10 exchanges |

| Chunk size | 500 characters |

| Vector dimensions | 384 (MiniLM) |



\---



\## 🔮 Future Improvements



\- \[ ] Support for multiple PDF uploads

\- \[ ] Chat history export

\- \[ ] Voice input/output

\- \[ ] Deploy to Streamlit Cloud

\- \[ ] Support for DOCX and TXT files

\- \[ ] User authentication



\---



\## 👩‍💻 Author



\*\*Dhivyadharshini V\*\* — AI \& Python Developer



\[!\[GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat\&logo=github)](https://github.com/DhivyadharshiniCoder)



\---



\## 📄 License



This project is licensed under the MIT License.



\---



<div align="center">

⭐ If you found this project helpful, please give it a star!

</div>

