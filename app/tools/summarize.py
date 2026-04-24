"""Text summarization tool."""


def summarize_text(text: str) -> str:
    """Summarize a long piece of text.

    This is a placeholder that returns a marker; the agent loop
    handles the actual summarization via the LLM.

    Args:
        text: The text to summarize.

    Returns:
        Summarization marker for the agent to process.
    """
    return f"[SUMMARIZE_REQUEST] Summarize the following text:\n{text}"
