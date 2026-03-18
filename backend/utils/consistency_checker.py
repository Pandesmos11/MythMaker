from typing import Dict, List, Any, Optional
import re
import networkx as nx
from datetime import datetime

class ConsistencyChecker:
    """
    Advanced consistency checking utility for world-building and narrative generation.
    
    Provides comprehensive checks across multiple dimensions:
    - Temporal consistency
    - Character-location references
    - Naming conventions
    - Logical constraints
    - Narrative coherence
    """
    
    @classmethod
    def generate_consistency_report(cls, world_data: Dict[str, Any]) -> Dict[str, List[str]]:
        """
        Generate a comprehensive consistency report for a generated world.
        
        Args:
            world_data: A dictionary containing world generation data
        
        Returns:
            A dictionary of consistency warnings
        """
        report = {
            'timeline_warnings': [],
            'character_reference_warnings': [],
            'naming_warnings': [],
            'logical_warnings': []
        }
        
        # Extract components
        events = world_data.get('events', [])
        characters = world_data.get('characters', [])
        locations = world_data.get('locations', [])
        
        # Run consistency checks
        report['timeline_warnings'].extend(cls.check_timeline_consistency(events))
        report['character_reference_warnings'].extend(
            cls.validate_character_references(characters, locations)
        )
        
        # Check world name and component names
        report['naming_warnings'].extend(
            cls.check_naming_conventions(world_data.get('name', ''), 'world')
        )
        
        # Additional logical checks
        report['logical_warnings'].extend(
            cls.check_logical_constraints(world_data)
        )
        
        return report
    
    @classmethod
    def check_timeline_consistency(cls, events: List[Dict[str, Any]]) -> List[str]:
        """
        Check for timeline inconsistencies in a list of events.
        
        Args:
            events: A list of event dictionaries with 'date' or 'year' keys
        
        Returns:
            A list of inconsistency warnings
        """
        warnings = []
        
        # Sort events by date
        try:
            sorted_events = sorted(
                events, 
                key=lambda e: e.get('date') or e.get('year', 0)
            )
        except TypeError:
            return ["Unable to sort events due to inconsistent date formats"]
        
        # Check for chronological anomalies
        for i in range(1, len(sorted_events)):
            prev_event = sorted_events[i-1]
            curr_event = sorted_events[i]
            
            # Check for potential time travel or impossible sequences
            if (curr_event.get('date') or curr_event.get('year', 0) < 
                prev_event.get('date') or prev_event.get('year', 0)):
                warnings.append(
                    f"Potential timeline inconsistency between events: "
                    f"{prev_event.get('name', 'Unknown')} and {curr_event.get('name', 'Unknown')}"
                )
        
        return warnings
    
    @classmethod
    def validate_character_references(
        cls, 
        characters: List[Dict[str, Any]], 
        locations: List[Dict[str, Any]]
    ) -> List[str]:
        """
        Check if character references to locations are consistent.
        
        Args:
            characters: List of character dictionaries
            locations: List of location dictionaries
        
        Returns:
            A list of reference inconsistency warnings
        """
        warnings = []
        
        # Create a graph of character-location relationships
        G = nx.DiGraph()
        
        # Add characters and locations as nodes
        for char in characters:
            G.add_node(char['name'], type='character')
        for loc in locations:
            G.add_node(loc['name'], type='location')
        
        # Add edges based on character origins and current locations
        for char in characters:
            origin = char.get('origin')
            current_location = char.get('current_location')
            
            if origin and origin not in [loc['name'] for loc in locations]:
                warnings.append(f"Character {char['name']} has an undefined origin: {origin}")
            
            if current_location and current_location not in [loc['name'] for loc in locations]:
                warnings.append(f"Character {char['name']} is in an undefined location: {current_location}")
        
        return warnings
    
    @classmethod
    def check_naming_conventions(
        cls, 
        name: str, 
        context: str = 'generic'
    ) -> List[str]:
        """
        Check if a name follows basic naming conventions.
        
        Args:
            name: The name to check
            context: Context of the name (character, location, etc.)
        
        Returns:
            A list of naming convention warnings
        """
        warnings = []
        
        # Basic length check
        if len(name) < 2:
            warnings.append(f"{context.capitalize()} name is too short: {name}")
        
        # Check for special characters (allow some based on context)
        if context == 'character':
            if not re.match(r'^[A-Za-z\'\- ]+$', name):
                warnings.append(f"Unusual characters in character name: {name}")
        
        elif context == 'location':
            if not re.match(r'^[A-Za-z\'\- ]+$', name):
                warnings.append(f"Unusual characters in location name: {name}")
        
        # Capitalization check
        if not name[0].isupper():
            warnings.append(f"{context.capitalize()} name should start with a capital letter: {name}")
        
        return warnings
    
    @classmethod
    def check_logical_constraints(cls, world_data: Dict[str, Any]) -> List[str]:
        """
        Perform additional logical consistency checks on world data.
        
        Args:
            world_data: Comprehensive world generation data
        
        Returns:
            A list of logical inconsistency warnings
        """
        warnings = []
        
        # Check genre-specific logical constraints
        genre = world_data.get('genre', '').lower()
        
        if genre == 'fantasy':
            # Fantasy-specific checks
            magic_system = world_data.get('magic_system', {})
            if not magic_system:
                warnings.append("Fantasy world lacks defined magic system")
        
        elif genre == 'sci-fi':
            # Sci-fi-specific checks
            technology_level = world_data.get('technology_level', '')
            if not technology_level:
                warnings.append("Sci-fi world lacks defined technology level")
        
        # Cross-domain logical checks
        characters = world_data.get('characters', [])
        locations = world_data.get('locations', [])
        
        # Check character diversity
        if len(characters) < 3:
            warnings.append("World has very few defined characters")
        
        # Check location diversity
        if len(locations) < 2:
            warnings.append("World has insufficient location diversity")
        
        return warnings
