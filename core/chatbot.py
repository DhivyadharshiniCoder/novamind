# core/chatbot.py
from core.memory import ConversationMemory
from core.model_loader import load_model

class NovaMindChatbot:
    def __init__(self):
        self.client = load_model()
        self.memory = ConversationMemory(max_history=10)
        self.model = "llama-3.3-70b-versatile"

        # PDF context — None when no PDF is loaded
        self.pdf_context = None

    def set_pdf_context(self, chunks: list, index, embedding_model):
        """Called when a PDF is uploaded and processed."""
        self.pdf_context = {
            "chunks": chunks,
            "index": index,
            "embedding_model": embedding_model
        }

    def clear_pdf_context(self):
        """Called when PDF is removed."""
        self.pdf_context = None

    def _get_relevant_pdf_context(self, user_message: str) -> str:
        """Search PDF for content relevant to the user's question."""
        if not self.pdf_context:
            return ""

        from rag.vector_store import search_similar_chunks
        relevant_chunks = search_similar_chunks(
            user_message,
            self.pdf_context["index"],
            self.pdf_context["chunks"],
            self.pdf_context["embedding_model"]
        )

        if relevant_chunks:
            context = "\n\n".join(relevant_chunks)
            return f"Relevant content from uploaded document:\n{context}"

        return ""

    def _build_messages(self, user_message: str) -> list:
        # Get PDF context if available
        pdf_context = self._get_relevant_pdf_context(user_message)

        # Build system prompt
        if pdf_context:
            system_content = (
                "You are NovaMind, a helpful AI assistant. "
                "The user has uploaded a document. Use the following "
                "extracted content to answer their question accurately.\n\n"
                f"{pdf_context}\n\n"
                "If the answer is in the document, use it. "
                "Otherwise answer from your general knowledge."
            )
        else:
            system_content = (
                "You are NovaMind, a helpful and intelligent AI assistant. "
                "Answer questions clearly, concisely, and accurately. "
                "Be friendly and professional."
            )

        messages = [{"role": "system", "content": system_content}]

        # Add conversation history
        for exchange in self.memory.history:
            messages.append({"role": "user", "content": exchange["user"]})
            messages.append({"role": "assistant", "content": exchange["bot"]})

        # Add current message
        messages.append({"role": "user", "content": user_message})
        return messages

    def generate_response(self, user_message: str) -> str:
        if not user_message.strip():
            return "Please enter a message."
        try:
            messages = self._build_messages(user_message)
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1024,
                temperature=0.7
            )
            bot_response = response.choices[0].message.content
            self.memory.add_exchange(user_message, bot_response)
            return bot_response
        except Exception as e:
            return f"Error: {str(e)}. Please check your API key."

    def clear_memory(self):
        self.memory.clear()

    def get_history(self):
        return self.memory.history