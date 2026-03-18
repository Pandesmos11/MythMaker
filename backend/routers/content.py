from fastapi import APIRouter, HTTPException
from typing import Optional
from loguru import logger
from backend.models.schemas import RelationshipRequest, ContentQueryRequest
from backend.services.content_service import ContentService

router = APIRouter(prefix="/api")
content_service = ContentService()

@router.post("/relationships/add")
async def add_relationship(request: RelationshipRequest):
    try:
        await content_service.add_relationship(
            request.from_id,
            request.to_id,
            request.relationship_type
        )
        return {"status": "success"}
    except Exception as e:
        logger.error(f"Failed to add relationship: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/content/{content_id}/related")
async def get_related_content(content_id: str, relationship_type: Optional[str] = None):
    try:
        logger.info(f"Getting related content for {content_id} with type {relationship_type}")
        related_items = await content_service.get_related_content(content_id, relationship_type)
        
        result = {
            "related_items": [
                {
                    "id": item.id,
                    "type": item.type,
                    "name": item.name,
                    "content": item.content,
                    "tags": list(item.tags)
                } for item in related_items
            ]
        }
        logger.info(f"Returning related items: {result}")
        return result
    except Exception as e:
        logger.error(f"Failed to get related content: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/content/{content_id}/consistency")
async def check_content_consistency(content_id: str):
    try:
        logger.info(f"Checking consistency for content {content_id}")
        issues = await content_service.check_consistency(content_id)
        logger.info(f"Found {len(issues)} consistency issues")
        return {"consistency_issues": issues}
    except Exception as e:
        logger.error(f"Failed to check consistency: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/content")
async def list_all_content():
    try:
        logger.info("Listing all content")
        items = await content_service.find_content_by_type(None)  # None means all types
        
        result = {
            "items": [
                {
                    "id": item.id,
                    "type": item.type,
                    "name": item.name,
                    "content": item.content,
                    "tags": list(item.tags),
                    "created_at": item.created_at.isoformat()
                } for item in items
            ]
        }
        logger.info(f"Found {len(result['items'])} items")
        return result
    except Exception as e:
        logger.error(f"Failed to list content: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/content/{content_id}")
async def delete_content(content_id: str):
    try:
        logger.info(f"Deleting content {content_id}")
        await content_service.delete_content(content_id)
        return {"status": "success", "message": f"Content {content_id} deleted successfully"}
    except Exception as e:
        logger.error(f"Failed to delete content: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/content/search")
async def search_content(request: ContentQueryRequest):
    try:
        if request.tags:
            items = await content_service.find_content_by_tag(set(request.tags))
        else:
            items = await content_service.find_content_by_type(request.content_type)
            
        return {
            "results": [
                {
                    "id": item.id,
                    "type": item.type,
                    "name": item.name,
                    "content": item.content,
                    "tags": list(item.tags)
                } for item in items
            ]
        }
    except Exception as e:
        logger.error(f"Failed to search content: {e}")
        raise HTTPException(status_code=400, detail=str(e))
