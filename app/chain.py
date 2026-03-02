import logging
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from app.llm import get_llm

logger = logging.getLogger(__name__)


def build_chain() -> ConversationChain:
    logger.info("Building conversation chain")
    chain = ConversationChain(
        llm=get_llm(),
        memory=ConversationBufferMemory(),
        verbose=False,
    )
    logger.info("Conversation chain ready")
    return chain
