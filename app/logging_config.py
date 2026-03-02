import logging
import logging.handlers
from pathlib import Path


def setup_logging() -> None:
    from app.config import settings  # imported inside to avoid circular imports

    log_path = Path(settings.LOG_FILE)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    fmt = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"

    handlers = [
        logging.StreamHandler(),
        logging.handlers.RotatingFileHandler(
            log_path,
            maxBytes=5 * 1024 * 1024,  # 5 MB per file
            backupCount=3,
            encoding="utf-8",
        ),
    ]

    logging.basicConfig(level=log_level, format=fmt, handlers=handlers)
