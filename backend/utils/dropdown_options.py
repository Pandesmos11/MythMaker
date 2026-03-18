from typing import List, Dict

class LoreGenerationDropdowns:
    """
    Provides predefined dropdown options for lore generation
    with rich, descriptive metadata to guide user selection.
    """
    
    @classmethod
    def get_lore_type_descriptions(cls):
        """
        Returns detailed descriptions for each lore type.
        
        These descriptions help users understand the nuanced 
        differences between lore generation types.
        """
        return {
            "ancient_legend": {
                "label": "Ancient Legend",
                "description": "A profound narrative passed down through generations, capturing mythical events that shaped the world's understanding of its own history.",
                "complexity": "High",
                "typical_length": "Medium to Long"
            },
            "creation_myth": {
                "label": "Creation Myth", 
                "description": "A foundational story explaining the origins of the world, its people, or fundamental natural phenomena, often involving divine or primordial beings.",
                "complexity": "Very High",
                "typical_length": "Long"
            },
            "historical_chronicle": {
                "label": "Historical Chronicle",
                "description": "A factual, chronological account of significant events, focusing on accuracy, dates, and verifiable historical details.",
                "complexity": "Medium",
                "typical_length": "Short to Medium"
            },
            "local_folklore": {
                "label": "Local Folklore",
                "description": "Intimate, region-specific stories that reflect the cultural identity, traditions, and unique perspectives of a particular community.",
                "complexity": "Low",
                "typical_length": "Short"
            },
            "religious_parable": {
                "label": "Religious Parable",
                "description": "A narrative with moral or spiritual teachings, often allegorical, designed to illustrate a fundamental philosophical or ethical principle.",
                "complexity": "Medium",
                "typical_length": "Short"
            },
            "royal_lineage": {
                "label": "Royal Lineage",
                "description": "A detailed genealogical narrative tracking the history, achievements, and significant moments of a royal family or dynasty.",
                "complexity": "High",
                "typical_length": "Medium to Long"
            },
            "tribal_origin_story": {
                "label": "Tribal Origin Story",
                "description": "A narrative explaining the beginnings, migrations, and foundational experiences of a specific tribal group or culture.",
                "complexity": "Medium",
                "typical_length": "Medium"
            }
        }
    
    @classmethod
    def get_tone_type_descriptions(cls):
        """
        Returns detailed descriptions for each tone type.
        
        These descriptions help users understand the emotional 
        and narrative nuances of different tones.
        """
        return {
            "heroic_grand": {
                "label": "Heroic & Grand",
                "description": "An epic, celebratory tone that emphasizes courage, achievement, and larger-than-life accomplishments.",
                "emotional_intensity": "High",
                "recommended_genres": ["Fantasy", "Historical Epic"]
            },
            "mysterious_cryptic": {
                "label": "Mysterious & Cryptic", 
                "description": "An enigmatic tone that hints at hidden depths, secrets, and unresolved questions, creating an atmosphere of intrigue.",
                "emotional_intensity": "Medium",
                "recommended_genres": ["Horror", "Supernatural"]
            },
            "tragic_melancholic": {
                "label": "Tragic & Melancholic",
                "description": "A somber, emotionally profound tone that explores loss, suffering, and the profound depths of human (or non-human) emotional experience.",
                "emotional_intensity": "Very High",
                "recommended_genres": ["Drama", "Dark Fantasy"]
            },
            "whimsical_lighthearted": {
                "label": "Whimsical & Lighthearted",
                "description": "A playful, joyful tone that embraces humor, unexpected twists, and a sense of wonder and delight.",
                "emotional_intensity": "Low",
                "recommended_genres": ["Comedy", "Children's Fantasy"]
            },
            "dark_ominous": {
                "label": "Dark & Ominous",
                "description": "A foreboding tone that suggests underlying threats, psychological tension, and impending doom.",
                "emotional_intensity": "High",
                "recommended_genres": ["Horror", "Grimdark Fantasy"]
            },
            "inspirational_uplifting": {
                "label": "Inspirational & Uplifting",
                "description": "A motivational tone that focuses on hope, personal growth, overcoming challenges, and the triumph of the human (or character) spirit.",
                "emotional_intensity": "Medium",
                "recommended_genres": ["Motivational", "Heroic Fantasy"]
            },
            "scholarly_factual": {
                "label": "Scholarly & Factual",
                "description": "A precise, academic tone that prioritizes objectivity, detailed analysis, and systematic presentation of information.",
                "emotional_intensity": "Low",
                "recommended_genres": ["Historical", "Scientific"]
            }
        }
    
    @classmethod
    def get_lore_types(cls):
        """
        Returns a list of lore type dropdown options.
        
        Returns:
            List of dictionaries with 'value' and 'label' keys
        """
        return [
            {"value": key, "label": details["label"]} 
            for key, details in cls.get_lore_type_descriptions().items()
        ]
    
    @classmethod
    def get_tone_types(cls):
        """
        Returns a list of tone type dropdown options.
        
        Returns:
            List of dictionaries with 'value' and 'label' keys
        """
        return [
            {"value": key, "label": details["label"]} 
            for key, details in cls.get_tone_type_descriptions().items()
        ]
