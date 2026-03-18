# AI Mythmaker

## Version 1.2
AI-driven content generation platform for tabletop RPGs and narrative storytelling.

**Key Features:**
- Dropdown menus for Lore Type and Tone
- Dynamic API endpoint for dropdown options
- Enhanced lore generation with predefined types and tones

## Overview
AI Mythmaker is a fantasy world generation tool powered by OpenAI's GPT models, designed to help storytellers, game masters, and creative writers generate rich, detailed lore and world-building content.

## Features
- Generate lore with customizable types and tones
- Create detailed world descriptions
- Generate unique characters
- Intuitive web interface

## Prerequisites
- Python 3.9+
- OpenAI API Key

## Installation
1. Clone the repository
2. Create a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Set up your OpenAI API key in a `.env` file
5. Run the application: `uvicorn backend.main:app --reload`

## Usage
Access the web interface at `http://localhost:8000` and start generating lore, worlds, and characters!

## Technologies
- FastAPI
- OpenAI GPT
- Pydantic
- Jinja2
- Uvicorn

## License
[Shane Potts 2025]

## Contributing
Contributions are welcome! Please read the contributing guidelines before getting started.
