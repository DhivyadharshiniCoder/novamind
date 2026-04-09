# utils/helpers.py
# Small reusable helper functions

def format_file_size(size_bytes: int) -> str:
    """Convert bytes to human-readable size."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 ** 2):.1f} MB"

def sanitize_input(text: str) -> str:
    """
    Clean user input before sending to model.
    Strips whitespace and limits length.
    """
    text = text.strip()
    if len(text) > 1000:
        text = text[:1000]  # Prevent extremely long inputs
    return text

def is_valid_input(text: str) -> bool:
    """Check if user input is worth processing."""
    return bool(text and text.strip() and len(text.strip()) >= 1)