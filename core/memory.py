# core/memory.py
# Manages conversation history for context-aware responses

class ConversationMemory:
    def __init__(self, max_history: int = 10):
        """
        max_history: how many past exchanges to remember.
        Keeping it at 10 prevents the model from getting
        too much context and slowing down.
        """
        self.history = []
        self.max_history = max_history

    def add_exchange(self, user_message: str, bot_response: str):
        """Save one user+bot exchange to memory."""
        self.history.append({
            "user": user_message,
            "bot": bot_response
        })
        # Keep only the last N exchanges to save memory
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def get_context(self) -> str:
        """
        Build a single string of past conversation.
        This gets fed to the model so it understands context.
        """
        if not self.history:
            return ""

        context = ""
        for exchange in self.history:
            context += f"User: {exchange['user']}\n"
            context += f"Assistant: {exchange['bot']}\n"
        return context.strip()

    def clear(self):
        """Reset the conversation — used by the 'Clear Chat' button."""
        self.history = []

    def is_empty(self) -> bool:
        """Check if there's any history yet."""
        return len(self.history) == 0