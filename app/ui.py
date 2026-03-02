import logging
import panel as pn
from app.chain import build_chain
from app.config import settings

logger = logging.getLogger(__name__)
pn.extension(sizing_mode="stretch_width")

_chain = None


def _get_chain():
    """Lazy-load the chain (shared across all requests in a session)."""
    global _chain
    if _chain is None:
        _chain = build_chain()
    return _chain


def _respond(contents: str, user: str, instance: pn.chat.ChatInterface):
    """Callback fired on every user message."""
    if not contents or not contents.strip():
        yield "⚠️ Please type a message before sending."
        return

    chain = _get_chain()

    try:
        logger.info(f"User input: {contents[:80]}...")
        response = chain.predict(input=contents.strip())
        logger.info("Response generated successfully")
        yield response
    except Exception as e:
        logger.exception("Error during inference")
        yield f"⚠️ Something went wrong: {str(e)}"


def create_app() -> pn.template.FastListTemplate:
    chat = pn.chat.ChatInterface(
        callback=_respond,
        callback_user="Mistral AI 🤖",
        show_rerun=False,
        show_undo=False,
        show_clear=True,
        placeholder_text="Ask me anything...",
        height=700,
    )

    # Greeting message on load
    chat.send(
        "👋 Hello! I'm **Mistral AI** running locally on your machine. How can I help?",
        user="Mistral AI 🤖",
        respond=False,
    )

    return pn.template.FastListTemplate(
        title=settings.APP_TITLE,
        main=[chat],
        header_background="#2C3E50",
        accent_base_color="#3498DB",
    )
