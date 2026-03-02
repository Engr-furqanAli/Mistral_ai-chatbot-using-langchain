# Logging must be set up before any other app imports
from app.logging_config import setup_logging
setup_logging()

from app.ui import create_app

app = create_app()
app.servable()
