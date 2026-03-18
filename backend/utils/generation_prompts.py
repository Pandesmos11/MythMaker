from typing import Dict, Any

def generate_world_prompt(setting_name: str, genre: str, description: str = "") -> Dict[str, Any]:
    """
    Generate a structured prompt for world creation
    
    Args:
        setting_name (str): Name of the world/setting
        genre (str): Genre of the world
        description (str, optional): Additional description or context
    
    Returns:
        Dict containing system and user messages for world generation
    """
    return {
        "messages": [
            {
                "role": "system", 
                "content": "You are an expert world-building assistant creating rich, immersive fictional settings. "
                           "Provide detailed, consistent information that can be used for RPGs or storytelling."
            },
            {
                "role": "user", 
                "content": f"""Create a comprehensive world description for a {genre} setting named {setting_name}.
                
                Key Elements to Include:
                - Geographical overview
                - Major political/social structures
                - Unique cultural characteristics
                - Potential conflict points or tensions
                - Hints at deeper lore and mysteries
                
                Additional Context: {description}
                
                Provide the response in a structured, easy-to-read format that highlights key aspects of the world."""
            }
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,  # Balanced creativity
        "max_tokens": 1000   # Limit response length
    }

def generate_character_prompt(race: str, role: str, character_class: str = "Unknown", name: str = "") -> Dict[str, Any]:
    """
    Generate a structured prompt for character creation
    
    Args:
        race (str): Character's race/species
        role (str): Character's primary role/profession
        character_class (str, optional): Character's specific class/specialization
    
    Returns:
        Dict containing system and user messages for character generation
    """
    return {
        "messages": [
            {
                "role": "system", 
                "content": "You are an advanced character creation assistant. "
                           "Generate multi-dimensional characters with depth, motivations, and potential story arcs."
            },
            {
                "role": "user", 
                "content": f"""Create a detailed character profile for {name if name else 'a'} {race} {role} of class {character_class}.
                
                Character Profile Components:
                - Basic background and origin
                - Personality traits and motivations
                - Key skills and abilities
                - Potential character development arc
                - Interesting quirks or secrets
                
                Ensure the character feels authentic and has potential for compelling storytelling."""
            }
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,
        "max_tokens": 1000
    }

def generate_lore_prompt(name: str, lore_type: str, tone: str) -> Dict[str, Any]:
    """
    Generate a structured prompt for lore creation
    
    Args:
        name (str): Name of the lore subject
        lore_type (str): Type of lore 
        tone (str): Tone of the lore description
    
    Returns:
        Dict containing system and user messages for lore generation
    """
    # Mapping of lore types to additional context
    lore_type_context = {
        "ancient_legend": "A legendary tale of great age, passed down through countless generations",
        "creation_myth": "A foundational story explaining the origins of the world, people, or significant natural phenomena",
        "historical_chronicle": "A detailed account of a significant historical event or period",
        "local_folklore": "A traditional story specific to a particular region or community",
        "religious_parable": "A narrative that conveys spiritual or moral teachings",
        "royal_lineage": "A story tracing the history and significance of a royal or noble family",
        "tribal_origin_story": "A narrative explaining the beginnings and early history of a specific tribe or people"
    }
    
    # Mapping of tones to narrative styles and generation instructions
    tone_context = {
        "heroic_grand": {
            "description": "epic, sweeping, and celebrating extraordinary achievements",
            "focus": "Emphasize heroism, great deeds, and larger-than-life characters"
        },
        "mysterious_cryptic": {
            "description": "enigmatic, intriguing, with hidden meanings",
            "focus": "Create an air of intrigue, with subtle hints and unresolved questions"
        },
        "tragic_melancholic": {
            "description": "sorrowful, emotionally profound, highlighting loss and suffering",
            "focus": "Explore deep emotional depths, personal struggles, and poignant moments"
        },
        "whimsical_lighthearted": {
            "description": "playful, amusing, with a sense of wonder and joy",
            "focus": "Inject humor, unexpected twists, and a sense of magical possibility"
        },
        "dark_ominous": {
            "description": "foreboding, intense, with an underlying sense of threat",
            "focus": "Build tension, explore darker themes, hint at unseen dangers"
        },
        "inspirational_uplifting": {
            "description": "motivational, hopeful, celebrating resilience and triumph",
            "focus": "Highlight personal growth, overcoming challenges, and positive transformation"
        },
        "scholarly_factual": {
            "description": "precise, detailed, with an academic approach",
            "focus": "Provide comprehensive information, cite sources, maintain objectivity"
        }
    }
    
    return {
        "messages": [
            {
                "role": "system", 
                "content": "You are a master storyteller specializing in creating rich, nuanced lore. "
                           "Craft narratives that are engaging, consistent, and spark imagination."
            },
            {
                "role": "user", 
                "content": f"""Create a {tone_context[tone]['description']} lore description for a {lore_type} named {name}.
                
                Context: {lore_type_context[lore_type]}
                
                Narrative Focus: {tone_context[tone]['focus']}
                
                Lore Creation Guidelines:
                - Provide comprehensive historical or mythological context
                - Include key figures, events, or pivotal moments
                - Highlight cultural or historical significance
                - Create potential story hooks or narrative depth
                - Maintain a {tone_context[tone]['description']} narrative style
                
                Ensure the lore feels authentic, compelling, and adds meaningful depth to the world."""
            }
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,
        "max_tokens": 1000
    }
