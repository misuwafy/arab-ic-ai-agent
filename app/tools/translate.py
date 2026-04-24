"""Translation tool using the LLM itself (no external API needed)."""


def translate_text(text: str, target_language: str = "English") -> str:
    """Translate text between Arabic and English.

    This is a placeholder that returns a marker; the agent loop
    handles the actual translation via the LLM.

    Args:
        text: The text to translate.
        target_language: Target language ('Arabic' or 'English').

    Returns:
        Translation marker for the agent to process.
    """
    return (
        f"[TRANSLATE_REQUEST] Translate the following to "
        f"{target_language}:\n{text}"
    )
