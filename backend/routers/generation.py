from fastapi import APIRouter, HTTPException
from loguru import logger
from backend.models.schemas import (
    WorldGenerationRequest,
    CharacterGenerationRequest,
    LoreGenerationRequest,
    MapGenerationRequest,
    SceneGenerationRequest
)
from backend.services.openai_service import OpenAIService
from backend.services.content_service import ContentService
from backend.utils.map_generator import FantasyMapGenerator
from backend.utils.dropdown_options import LoreGenerationDropdowns
from fastapi.responses import HTMLResponse

router = APIRouter(prefix="/api")
openai_service = OpenAIService()
content_service = ContentService()

@router.post("/generate-world")
async def generate_world(request: WorldGenerationRequest):
    try:
        logger.info(f"Generating world: {request.setting_name}")
        
        # Generate world content
        world_content = await openai_service.generate_world(
            setting_name=request.setting_name,
            genre=request.genre,
            description=request.description
        )
        
        # Save to content manager
        world_id = await content_service.add_content(
            content_type='world',
            name=request.setting_name,
            content={
                'description': world_content,
                'genre': request.genre
            },
            tags=set(request.tags)
        )
        
        logger.info(f"World generated successfully with ID: {world_id}")
        return {"world": world_content, "world_id": world_id}
    except Exception as e:
        logger.error(f"World generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-character")
async def generate_character(request: CharacterGenerationRequest):
    try:
        logger.info(f"Generating character: {request.role} {request.race}")
        
        # Generate character content
        character_content = await openai_service.generate_character(
            race=request.race,
            role=request.role,
            character_class=request.class_,
            name=request.name
        )
        
        # Save to content manager
        character_id = await content_service.add_content(
            content_type='character',
            name=request.name or f"{request.race} {request.role}",
            content={
                'description': character_content,
                'race': request.race,
                'role': request.role,
                'class': request.class_
            },
            tags=set(request.tags)
        )
        
        # Link to world if provided
        if request.world_id:
            await content_service.add_relationship(character_id, request.world_id, 'belongs_to')
            await content_service.add_relationship(request.world_id, character_id, 'has_character')
        
        return {
            "character": character_content,
            "character_id": character_id
        }
    except Exception as e:
        logger.error(f"Character generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-lore")
async def generate_lore(request: LoreGenerationRequest):
    try:
        # Get full descriptions from dropdown options
        lore_type_descriptions = LoreGenerationDropdowns.get_lore_type_descriptions()
        tone_type_descriptions = LoreGenerationDropdowns.get_tone_type_descriptions()
        
        # Validate input
        if request.type not in lore_type_descriptions:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid lore type. Must be one of: {list(lore_type_descriptions.keys())}"
            )
        
        if request.tone not in tone_type_descriptions:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid tone type. Must be one of: {list(tone_type_descriptions.keys())}"
            )
        
        lore_content = await openai_service.generate_lore(
            name=request.name,
            lore_type=request.type,
            tone=request.tone
        )
        
        return {"lore": lore_content}
    except Exception as e:
        logger.error(f"Lore generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate/map")
async def generate_map(request: MapGenerationRequest):
    try:
        # Initialize map generator
        generator = FantasyMapGenerator(width=request.width, height=request.height)
        
        # Organize features by type
        features = {
            'mountains': [],
            'forests': [],
            'rivers': [],
            'settlements': [],
            'compass': None,
            'terrains': []
        }
        
        for feature in request.features:
            if feature.type == 'mountain':
                features['mountains'].append({
                    'start_pos': feature.start,
                    'end_pos': feature.end,
                    'num_peaks': feature.peaks
                })
            elif feature.type == 'forest':
                features['forests'].append({
                    'center': feature.position,
                    'radius': feature.radius
                })
            elif feature.type == 'river':
                features['rivers'].append({
                    'points': feature.points
                })
            elif feature.type == 'settlement':
                features['settlements'].append({
                    'pos': feature.position,
                    'name': feature.name,
                    'size': feature.size
                })
            elif feature.type == 'compass':
                features['compass'] = {
                    'position': feature.position,
                    'size': int(feature.size) if feature.size.isdigit() else 40
                }
            elif feature.type == 'terrain':
                features['terrains'].append({
                    'region': feature.points,
                    'terrain_type': feature.terrain_type
                })
        
        # Add default compass rose if requested and not explicitly defined
        if request.include_compass and not features['compass']:
            features['compass'] = {
                'position': (request.width - 60, 60),  # Top right corner
                'size': 40
            }
        
        # Generate the map
        # Add terrain regions first as background
        for terrain in features['terrains']:
            generator.add_terrain_texture(**terrain)
        
        # Add other features on top of terrain
        for mountain in features['mountains']:
            generator.add_mountain_range(**mountain)
            
        for forest in features['forests']:
            generator.add_forest(**forest)
            
        for river in features['rivers']:
            generator.add_river(**river)
            
        for settlement in features['settlements']:
            generator.add_settlement(**settlement)
        
        # Calculate positions to place elements at the edges
        legend_x = 40  # Move legend to top left
        legend_y = 30  # Keep legend at top
        scale_bar_x = 40  # Keep scale bar at far left
        scale_bar_y = request.height - 40  # Keep scale bar at bottom
        compass_x = request.width - 80  # Keep compass at far right
        compass_y = 30  # Move compass to top
        
        # Add legend before compass rose
        if any(features.values()):
            generator.add_legend((legend_x, legend_y), features)
        
        # Add scale bar
        scale_bar_length = min(request.width // 5, 160)  # Make scale bar slightly smaller
        generator.add_scale_bar(
            position=(scale_bar_x, scale_bar_y),
            scale_length=scale_bar_length,
            units=getattr(request, 'scale_units', 'leagues')
        )
        
        # Add compass rose last so it's on top
        if features['compass']:
            # If compass position is not specified, place it in bottom right
            if not features['compass'].get('position'):
                features['compass']['position'] = (compass_x, compass_y)
            generator.add_compass_rose(**features['compass'])
        
        # Return SVG as HTML response
        return HTMLResponse(content=generator.dwg.tostring(), media_type="image/svg+xml")
        
    except Exception as e:
        logger.error(f"Map generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-scene")
async def generate_scene(request: SceneGenerationRequest):
    try:
        logger.info(f"Generating {request.scene_type} scene with difficulty {request.difficulty}")
        
        # Generate scene content
        scene_content = await openai_service.generate_scene(
            scene_type=request.scene_type,
            difficulty=request.difficulty,
            setting=request.setting,
            participants=request.participants,
            objectives=request.objectives,
            genre=request.genre
        )
        
        return {"scene": scene_content}
    except Exception as e:
        logger.error(f"Scene generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
