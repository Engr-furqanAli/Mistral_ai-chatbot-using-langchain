import logging
from functools import lru_cache
from langchain_community.llms import LlamaCpp
from app.config import settings

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def get_llm() -> LlamaCpp:
    logger.info(f"Loading LLM from: {settings.MODEL_PATH}")
    try:
        llm = LlamaCpp(
            model_path=settings.MODEL_PATH,
            n_gpu_layers=settings.GPU_LAYERS,
            max_tokens=settings.MAX_NEW_TOKENS,
            temperature=settings.TEMPERATURE,
            n_ctx=settings.CONTEXT_LENGTH,
            verbose=False,
        )
        logger.info("LLM loaded successfully")
        return llm
    except Exception as e:
        logger.exception("Failed to load LLM")
        raise RuntimeError(f"Could not load model: {e}") from e
