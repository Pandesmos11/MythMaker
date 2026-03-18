from typing import Dict, Any, List, Literal

SceneType = Literal["combat", "social", "exploration", "puzzle"]
DifficultyLevel = Literal["easy", "medium", "hard", "epic"]

def generate_scene_prompt(
    scene_type: SceneType,
    difficulty: DifficultyLevel,
    setting: str,
    participants: List[str],
    objectives: List[str] = None,
    genre: str = "fantasy"
) -> Dict[str, Any]:
    """
    Generate a structured prompt for scene/encounter creation
    
    Args:
        scene_type: Type of scene (combat, social, exploration, puzzle)
        difficulty: Difficulty level of the encounter
        setting: Where the scene takes place
        participants: List of key NPCs or monsters involved
        objectives: Optional list of specific goals or outcomes
        genre: The genre context for the scene
    
    Returns:
        Dict containing system and user messages for scene generation
    """
    type_prompts = {
        "combat": """Create a dynamic combat encounter that challenges the players while remaining fair and exciting.
                    Include tactical elements, environment interactions, and possible alternative approaches.""",
        "social": """Design a rich social interaction scene with clear stakes, multiple approaches to success,
                    and meaningful consequences for different outcomes.""",
        "exploration": """Craft an atmospheric exploration scene with discoveries, environmental challenges,
                         and multiple points of interest.""",
        "puzzle": """Design an engaging puzzle or mystery that can be solved through various means,
                    with clear clues and satisfying solutions."""
    }
    
    difficulty_context = {
        "easy": "Suitable for beginning players or low-stakes situations",
        "medium": "Challenging but manageable for experienced players",
        "hard": "Very challenging, requires careful strategy and teamwork",
        "epic": "Extremely difficult, potentially campaign-defining moment"
    }
    
    objectives_text = "\\n".join([f"- {obj}" for obj in (objectives or ["Create an engaging and memorable scene"])]) 
    
    return {
        "messages": [
            {
                "role": "system",
                "content": f"""You are an expert RPG scene designer and storyteller.
                              Create immersive, balanced, and engaging encounters that challenge players
                              while maintaining narrative coherence and excitement."""
            },
            {
                "role": "user",
                "content": f"""Create a {difficulty} {scene_type} scene in a {genre} setting.

                Location: {setting}

                Participants:
                {chr(10).join([f'- {p}' for p in participants])}

                Scene Objectives:
                {objectives_text}

                Type-Specific Guidelines:
                {type_prompts[scene_type]}

                Difficulty Context:
                {difficulty_context[difficulty]}

                Provide the scene in this structure:
                1. Scene Overview
                2. Setup & Environment
                3. Key NPCs/Opponents
                4. Possible Approaches
                5. Rewards & Consequences
                6. DM/GM Notes"""
            }
        ],
        "model": "gpt-3.5-turbo",
        "temperature": 0.7,
        "max_tokens": 1500
    }
