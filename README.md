# AI Mythmaker

**Shane Potts | Personal Project | 2025**

AI-driven content generation platform for tabletop RPGs and narrative storytelling, powered by OpenAI's GPT models.

---

## Overview

Mythmaker helps game masters, storytellers, and creative writers generate rich lore and world-building content on demand. Choose a lore type and tone from the dropdown menus, and the app generates detailed narrative content via a FastAPI backend connected to the OpenAI API.

## Features

- Generate lore with customizable types (history, legend, myth, etc.) and tones (dark, epic, whimsical, etc.)
- Create detailed world and location descriptions
- Generate unique characters with backstories
- Dynamic dropdown options served from the API
- Clean web interface accessible at localhost

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI (Python) |
| AI | OpenAI GPT (via API) |
| Data validation | Pydantic |
| Frontend | Jinja2 templates |
| Server | Uvicorn |

## Prerequisites

- Python 3.9+
- OpenAI API key

## Installation

```bash
# Clone the repo
git clone https://github.com/Pandesmos11/MythMaker.git
cd MythMaker

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scriptsctivate

# Install dependencies
pip install -r requirements.txt

# Add your OpenAI key to a .env file
echo "OPENAI_API_KEY=your_key_here" > .env

# Run the app
uvicorn backend.main:app --reload
```

Then open `http://localhost:8000` in your browser.

## License

Copyright 2025 Shane Potts
