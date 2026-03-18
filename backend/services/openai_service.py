from openai import OpenAI
from backend.config.settings import OPENAI_API_KEY
from backend.utils.generation_prompts import generate_world_prompt, generate_character_prompt, generate_lore_prompt
from backend.utils.scene_prompts import generate_scene_prompt
from loguru import logger

class OpenAIService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    async def generate_world(self, setting_name: str, genre: str, description: str = "") -> str:
        try:
            world_prompt = generate_world_prompt(
                setting_name=setting_name,
                genre=genre,
                description=description
            )
            response = self.client.chat.completions.create(**world_prompt)
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"World generation failed: {e}")
            raise

    async def generate_character(self, race: str, role: str, character_class: str = "Unknown", name: str = "") -> str:
        try:
            character_prompt = generate_character_prompt(
                race=race,
                role=role,
                character_class=character_class,
                name=name
            )
            response = self.client.chat.completions.create(**character_prompt)
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Character generation failed: {e}")
            raise

    async def generate_lore(self, name: str, lore_type: str, tone: str) -> str:
        try:
            lore_prompt = generate_lore_prompt(
                name=name,
                lore_type=lore_type,
                tone=tone
            )
            response = self.client.chat.completions.create(**lore_prompt)
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Lore generation failed: {e}")
            raise

    async def generate_scene(self, scene_type, difficulty, setting, participants, objectives=None, genre="fantasy") -> str:
        try:
            scene_prompt = generate_scene_prompt(
                scene_type=scene_type,
                difficulty=difficulty,
                setting=setting,
                participants=participants,
                objectives=objectives or [],
                genre=genre
            )
            response = self.client.chat.completions.create(**scene_prompt)
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Scene generation failed: {e}")
            raise
