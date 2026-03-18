import os
import pathlib
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base directory
BASE_DIR = pathlib.Path(__file__).parent.parent.parent

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Application Settings
APP_TITLE = "AI Mythmaker"
APP_DESCRIPTION = "An AI-powered world and character generation platform for RPGs and storytelling"
APP_VERSION = "0.3.1"

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "{time} {level} {message}"
LOG_FILE = "app.log"
LOG_ROTATION = "10 MB"

# Frontend paths
TEMPLATES_DIR = str(BASE_DIR / "frontend" / "templates")
STATIC_DIR = str(BASE_DIR / "frontend" / "static")
