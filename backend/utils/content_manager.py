from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from datetime import datetime
import json
import os
from pathlib import Path

@dataclass
class ContentItem:
    id: str
    type: str  # 'world', 'character', 'location', 'lore', 'scene'
    name: str
    content: Dict
    created_at: datetime
    relationships: Dict[str, List[str]]  # type -> [id1, id2, ...]
    tags: Set[str]

class ContentManager:
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            # Use a directory next to the current file
            current_dir = Path(__file__).parent.parent
            data_dir = current_dir / "data"
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.relationships_file = self.data_dir / "relationships.json"
        self.content_file = self.data_dir / "content.json"
        self.content = {}
        self.relationships = {}
        self.load_data()

    def load_data(self):
        """Load existing content and relationships"""
        try:
            if self.content_file.exists():
                with open(self.content_file, 'r') as f:
                    content_data = json.load(f)
                    for item_id, data in content_data.items():
                        data['created_at'] = datetime.fromisoformat(data['created_at'])
                        data['tags'] = set(data['tags'])
                        self.content[item_id] = ContentItem(**data)

            if self.relationships_file.exists():
                with open(self.relationships_file, 'r') as f:
                    self.relationships = json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            # Initialize empty if loading fails
            self.content = {}
            self.relationships = {}

    def save_data(self):
        """Save current content and relationships"""
        content_data = {}
        for item_id, item in self.content.items():
            item_dict = item.__dict__.copy()
            item_dict['created_at'] = item_dict['created_at'].isoformat()
            item_dict['tags'] = list(item_dict['tags'])
            content_data[item_id] = item_dict

        with open(self.content_file, 'w') as f:
            json.dump(content_data, f, indent=2)

        with open(self.relationships_file, 'w') as f:
            json.dump(self.relationships, f, indent=2)

    def add_content(self, content_type: str, name: str, content: Dict, tags: Set[str] = None) -> str:
        """Add new content and return its ID"""
        import uuid
        content_id = str(uuid.uuid4())
        self.content[content_id] = ContentItem(
            id=content_id,
            type=content_type,
            name=name,
            content=content,
            created_at=datetime.now(),
            relationships={},
            tags=tags or set()
        )
        self.relationships[content_id] = {}
        self.save_data()
        return content_id

    def add_relationship(self, from_id: str, to_id: str, rel_type: str):
        """Add a relationship between two content items"""
        if from_id not in self.content or to_id not in self.content:
            raise ValueError("Content items not found")

        if from_id not in self.relationships:
            self.relationships[from_id] = {}
        if rel_type not in self.relationships[from_id]:
            self.relationships[from_id][rel_type] = []
        
        if to_id not in self.relationships[from_id][rel_type]:
            self.relationships[from_id][rel_type].append(to_id)
            self.content[from_id].relationships = self.relationships[from_id]
            self.save_data()

    def get_related_content(self, content_id: str, rel_type: Optional[str] = None) -> List[ContentItem]:
        """Get all content related to the given item"""
        if content_id not in self.content:
            raise ValueError(f"Content {content_id} not found")

        related_ids = set()
        
        # Get outgoing relationships
        if content_id in self.relationships:
            if rel_type:
                related_ids.update(self.relationships[content_id].get(rel_type, []))
            else:
                for rel_items in self.relationships[content_id].values():
                    related_ids.update(rel_items)
        
        # Get incoming relationships
        for from_id, rels in self.relationships.items():
            if from_id == content_id:
                continue
            for rel_items in rels.values():
                if content_id in rel_items:
                    related_ids.add(from_id)
        
        return [self.content[rid] for rid in related_ids if rid in self.content]

    def check_consistency(self, content_id: str) -> List[Dict]:
        """Check for consistency issues with the given content"""
        if content_id not in self.content:
            raise ValueError("Content not found")

        issues = []
        item = self.content[content_id]
        related_items = self.get_related_content(content_id)

        # Check basic content structure
        if not item.content.get('description'):
            issues.append({
                'type': 'content',
                'severity': 'error',
                'message': f"'{item.name}' is missing a description"
            })

        # Check relationships
        if not related_items:
            issues.append({
                'type': 'relationships',
                'severity': 'warning',
                'message': f"'{item.name}' has no relationships with other content"
            })

        # Check content-specific consistency
        if item.type == 'character':
            if not item.content.get('race'):
                issues.append({
                    'type': 'character',
                    'severity': 'warning',
                    'message': f"Character '{item.name}' is missing race information"
                })
            if not item.content.get('role'):
                issues.append({
                    'type': 'character',
                    'severity': 'warning',
                    'message': f"Character '{item.name}' is missing role information"
                })
            
            # Check if character belongs to a world
            has_world = False
            for related in related_items:
                if related.type == 'world':
                    has_world = True
                    break
            if not has_world:
                issues.append({
                    'type': 'character',
                    'severity': 'warning',
                    'message': f"Character '{item.name}' is not associated with any world"
                })

        elif item.type == 'world':
            # Check if world has any characters
            has_characters = False
            for related in related_items:
                if related.type == 'character':
                    has_characters = True
                    break
            if not has_characters:
                issues.append({
                    'type': 'world',
                    'severity': 'info',
                    'message': f"World '{item.name}' has no characters yet"
                })

        return issues

    def find_content_by_tag(self, tags: Set[str]) -> List[ContentItem]:
        """Find content items that have all the specified tags"""
        return [
            item for item in self.content.values()
            if tags.issubset(item.tags)
        ]

    def find_content_by_type(self, content_type: str = None) -> List[ContentItem]:
        """Find all content items of a specific type, or all items if type is None"""
        if content_type is None:
            return list(self.content.values())
        return [
            item for item in self.content.values()
            if item.type == content_type
        ]
        
    def delete_content(self, content_id: str):
        """Delete a content item and its relationships"""
        if content_id not in self.content:
            raise ValueError(f"Content {content_id} not found")
            
        # Remove relationships where this content is the target
        for from_id, rels in list(self.relationships.items()):
            if from_id == content_id:
                continue
            for rel_type, targets in list(rels.items()):
                if content_id in targets:
                    targets.remove(content_id)
                if not targets:
                    del rels[rel_type]
            if not rels:
                del self.relationships[from_id]
                
        # Remove the content's own relationships
        if content_id in self.relationships:
            del self.relationships[content_id]
            
        # Remove the content itself
        del self.content[content_id]
        
        # Save changes
        self.save_data()
