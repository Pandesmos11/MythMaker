from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from backend.config.settings import TEMPLATES_DIR
from backend.utils.dropdown_options import LoreGenerationDropdowns
from typing import Dict, Any

router = APIRouter()
templates = Jinja2Templates(directory=TEMPLATES_DIR)

@router.get("/")
async def root(request: Request):
    """Serve the main application page"""
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/api/dropdown-options", response_model=Dict[str, Any])
async def get_dropdown_options():
    """
    Returns comprehensive dropdown options for lore generation.
    
    Provides:
    - Detailed lore type options with descriptions
    - Detailed tone type options with descriptions
    - Additional metadata to help users make informed selections
    """
    lore_types = LoreGenerationDropdowns.get_lore_type_descriptions()
    tone_types = LoreGenerationDropdowns.get_tone_type_descriptions()
    
    return {
        "lore_types": [
            {
                "value": key, 
                "label": details["label"],
                "description": details["description"],
                "complexity": details.get("complexity", "Medium"),
                "typical_length": details.get("typical_length", "Medium")
            } 
            for key, details in lore_types.items()
        ],
        "tone_types": [
            {
                "value": key, 
                "label": details["label"],
                "description": details["description"],
                "emotional_intensity": details.get("emotional_intensity", "Medium"),
                "recommended_genres": details.get("recommended_genres", [])
            } 
            for key, details in tone_types.items()
        ]
    }
