from typing import List, Optional, Tuple, Literal
from pydantic import BaseModel, Field
from enum import Enum

class LoreType(str, Enum):
    LEGEND = "Legend"
    MYTH = "Myth"
    HISTORICAL_EVENT = "Historical Event"
    CULTURAL_TRADITION = "Cultural Tradition"
    RELIGIOUS_STORY = "Religious Story"
    ORIGIN_STORY = "Origin Story"
    FOLK_TALE = "Folk Tale"

class LoreTone(str, Enum):
    EPIC = "Epic"
    MYSTERIOUS = "Mysterious"
    TRAGIC = "Tragic"
    HEROIC = "Heroic"
    WHIMSICAL = "Whimsical"
    DARK = "Dark"
    INSPIRATIONAL = "Inspirational"

class WorldGenerationRequest(BaseModel):
    setting_name: str = Field(..., min_length=1)
    genre: str = Field(..., min_length=1)
    description: str = Field(default="")
    tags: List[str] = Field(default_factory=list)

class CharacterGenerationRequest(BaseModel):
    name: str = Field(default="")
    role: str = Field(..., min_length=1)
    race: str = Field(..., min_length=1)
    class_: str = Field(default="Unknown")
    world_id: Optional[str] = None
    tags: List[str] = Field(default_factory=list)

class TerrainType(str, Enum):
    GRASSLAND = "grassland"
    DESERT = "desert"
    MOUNTAIN = "mountain"
    FOREST = "forest"
    WATER = "water"

class MapFeature(BaseModel):
    type: Literal['mountain', 'forest', 'river', 'settlement', 'compass', 'terrain']
    position: Tuple[float, float] = None
    name: str = ""
    size: str = "town"  # For settlements or compass rose
    radius: int = 40    # For forests or compass rose
    points: List[Tuple[float, float]] = []  # For rivers and terrain regions
    start: Tuple[float, float] = None
    end: Tuple[float, float] = None
    peaks: int = 5
    terrain_type: Optional[TerrainType] = None  # For terrain features

class MapGenerationRequest(BaseModel):
    width: int = 800
    height: int = 600
    features: List[MapFeature]
    include_compass: bool = True  # Whether to include a compass rose

class SceneType(str, Enum):
    COMBAT = "combat"
    SOCIAL = "social"
    EXPLORATION = "exploration"
    PUZZLE = "puzzle"

class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    EPIC = "epic"

class LoreGenerationRequest(BaseModel):
    type: str = Field(..., 
        description="Specific type of lore to generate"
    )
    name: str = Field(..., min_length=1, description="Name of the lore subject")
    tone: str = Field(..., 
        description="Narrative tone for the lore"
    )

class SceneGenerationRequest(BaseModel):
    scene_type: SceneType
    difficulty: DifficultyLevel
    setting: str = Field(..., min_length=1)
    participants: List[str] = Field(..., min_items=1)
    objectives: List[str] = Field(default_factory=list)
    genre: str = Field(default="fantasy")

class RelationshipRequest(BaseModel):
    from_id: str
    to_id: str
    relationship_type: str

class ContentQueryRequest(BaseModel):
    content_type: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
