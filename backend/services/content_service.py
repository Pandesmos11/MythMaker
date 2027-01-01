from typing import List, Optional, Set, Dict, Any
from backend.utils.content_manager import ContentManager
from loguru import logger

_shared_manager = ContentManager()

class ContentService:
    def __init__(self):
        # Every router must share one store, or each save overwrites the other's data
        self.content_manager = _shared_manager

    async def add_content(self, content_type: str, name: str, content: Dict[str, Any], tags: Set[str]) -> str:
        try:
            return self.content_manager.add_content(
                content_type=content_type,
                name=name,
                content=content,
                tags=tags
            )
        except Exception as e:
            logger.error(f"Failed to add content: {e}")
            raise

    async def add_relationship(self, from_id: str, to_id: str, relationship_type: str):
        try:
            self.content_manager.add_relationship(from_id, to_id, relationship_type)
        except Exception as e:
            logger.error(f"Failed to add relationship: {e}")
            raise

    async def get_related_content(self, content_id: str, relationship_type: Optional[str] = None):
        try:
            return self.content_manager.get_related_content(content_id, relationship_type)
        except Exception as e:
            logger.error(f"Failed to get related content: {e}")
            raise

    async def check_consistency(self, content_id: str):
        try:
            return self.content_manager.check_consistency(content_id)
        except Exception as e:
            logger.error(f"Failed to check consistency: {e}")
            raise

    async def find_content_by_tag(self, tags: Set[str]):
        try:
            return self.content_manager.find_content_by_tag(tags)
        except Exception as e:
            logger.error(f"Failed to find content by tag: {e}")
            raise

    async def find_content_by_type(self, content_type: str):
        try:
            return self.content_manager.find_content_by_type(content_type)
        except Exception as e:
            logger.error(f"Failed to find content by type: {e}")
            raise
            
    async def delete_content(self, content_id: str):
        try:
            self.content_manager.delete_content(content_id)
        except Exception as e:
            logger.error(f"Failed to delete content: {e}")
            raise
