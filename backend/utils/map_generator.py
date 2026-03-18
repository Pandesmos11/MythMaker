import random
from typing import List, Dict, Tuple
import svgwrite
import math

class FantasyMapGenerator:
    def __init__(self, width: int = 800, height: int = 600):
        # Add padding to accommodate legend, scale bar, and compass
        self.padding = 60
        self.width = width
        self.height = height
        total_width = width + 2*self.padding
        total_height = height + 2*self.padding
        self.dwg = svgwrite.Drawing(
            size=(f"{total_width}px", f"{total_height}px"),
            viewBox=f"0 0 {total_width} {total_height}"
        )
        
        # Add parchment background for entire area
        self.dwg.add(self.dwg.rect(
            insert=(0, 0),
            size=(width + 2*self.padding, height + 2*self.padding),
            fill='#f4d03f',
            opacity=0.3
        ))
        
        # Create a group for the main map content with translation to account for padding
        self.main_group = self.dwg.g()
        self.main_group.translate(self.padding, self.padding)
        self.dwg.add(self.main_group)
        
    def _generate_terrain_path(self, points: List[Tuple[float, float]], 
                             roughness: float = 1.5) -> List[Tuple[float, float]]:
        """Generate a natural-looking terrain path using midpoint displacement."""
        def midpoint(p1: Tuple[float, float], p2: Tuple[float, float], 
                    roughness: float) -> Tuple[float, float]:
            mid_x = (p1[0] + p2[0]) / 2
            mid_y = (p1[1] + p2[1]) / 2
            displacement = (random.random() - 0.5) * roughness
            return (mid_x, mid_y + displacement)
        
        if len(points) <= 2:
            return points
            
        new_points = []
        for i in range(len(points) - 1):
            p1 = points[i]
            p2 = points[i + 1]
            mid = midpoint(p1, p2, roughness * 20)
            new_points.extend([p1, mid])
        new_points.append(points[-1])
        
        return new_points

    def add_mountain_range(self, start_pos: Tuple[float, float], 
                         end_pos: Tuple[float, float], num_peaks: int = 5):
        """Add a mountain range between two points."""
        base_points = [(start_pos[0] + (end_pos[0] - start_pos[0]) * i / (num_peaks - 1),
                       start_pos[1] + (end_pos[1] - start_pos[1]) * i / (num_peaks - 1))
                      for i in range(num_peaks)]
        
        for x, y in base_points:
            # Draw mountain
            height = random.randint(30, 50)
            mountain = self.dwg.path(d=f'M {x-20} {y} L {x} {y-height} L {x+20} {y} Z',
                                   fill='#795548', stroke='#5d4037', stroke_width=2)
            self.main_group.add(mountain)
            
            # Add snow caps
            snow_height = height * 0.3
            snow = self.dwg.path(d=f'M {x-8} {y-height+snow_height} L {x} {y-height} L {x+8} {y-height+snow_height}',
                                fill='none', stroke='white', stroke_width=2)
            self.dwg.add(snow)

    def add_forest(self, center: Tuple[float, float], radius: int = 40):
        """Add a forest cluster."""
        num_trees = random.randint(5, 8)
        for _ in range(num_trees):
            x = center[0] + random.randint(-radius, radius)
            y = center[1] + random.randint(-radius, radius)
            # Draw tree
            trunk = self.dwg.line(start=(x, y), end=(x, y-15),
                                stroke='#5d4037', stroke_width=2)
            foliage = self.dwg.circle(center=(x, y-20), r=10,
                                    fill='#2e7d32', stroke='#1b5e20', stroke_width=1)
            self.dwg.add(trunk)
            self.dwg.add(foliage)

    def _get_text_bbox(self, text: str, pos: Tuple[float, float], font_size: int = 14) -> Tuple[float, float, float, float]:
        """Calculate the bounding box for a text label.
        
        Args:
            text: The text string
            pos: Position (x, y) of the text
            font_size: Font size in pixels
            
        Returns:
            Tuple of (min_x, min_y, max_x, max_y)
        """
        # Approximate text width based on character count and font size
        char_width = font_size * 0.6  # Approximate width per character
        text_width = len(text) * char_width
        text_height = font_size
        
        x, y = pos
        return (x, y - text_height/2, x + text_width, y + text_height/2)
    
    def _check_label_collision(self, bbox1: Tuple[float, float, float, float], 
                              bbox2: Tuple[float, float, float, float]) -> bool:
        """Check if two bounding boxes overlap."""
        return not (bbox1[2] < bbox2[0] or  # bbox1 is left of bbox2
                   bbox1[0] > bbox2[2] or  # bbox1 is right of bbox2
                   bbox1[3] < bbox2[1] or  # bbox1 is above bbox2
                   bbox1[1] > bbox2[3])    # bbox1 is below bbox2
    
    def _find_optimal_label_position(self, pos: Tuple[float, float], name: str, 
                                    existing_labels: List[Tuple[float, float, float, float]], 
                                    font_size: int = 14) -> Tuple[float, float]:
        """Find the optimal position for a label that doesn't overlap with existing labels.
        
        Args:
            pos: The anchor position (x, y) for the label
            name: The text to display
            existing_labels: List of bounding boxes for existing labels
            font_size: Font size in pixels
            
        Returns:
            Tuple of (x, y) for optimal label position
        """
        # Try different angles around the point
        radius = font_size * 1.2  # Base distance from point
        angles = [0, 45, 90, 135, 180, 225, 270, 315]  # Try 8 directions
        
        for r_mult in range(1, 4):  # Try up to 3 different distances
            current_radius = radius * r_mult
            for angle in angles:
                rad = math.radians(angle)
                test_pos = (pos[0] + current_radius * math.cos(rad),
                           pos[1] + current_radius * math.sin(rad))
                
                # Calculate bounding box for this position
                test_bbox = self._get_text_bbox(name, test_pos, font_size)
                
                # Check for collisions with existing labels
                collision = False
                for existing_bbox in existing_labels:
                    if self._check_label_collision(test_bbox, existing_bbox):
                        collision = True
                        break
                
                if not collision:
                    return test_pos
        
        # If no non-colliding position found, return original position
        return (pos[0] + radius, pos[1])
    
    def add_settlement(self, pos: Tuple[float, float], name: str, 
                      size: str = 'town'):
        """Add a settlement with a label."""
        if size == 'city':
            # Draw city symbol (larger settlement)
            self.dwg.add(self.dwg.circle(center=pos, r=6, 
                                       fill='#d32f2f', stroke='black', stroke_width=1))
        else:
            # Draw town symbol (smaller settlement)
            self.dwg.add(self.dwg.circle(center=pos, r=4, 
                                       fill='#f44336', stroke='black', stroke_width=1))
        
        # Find optimal label position
        if not hasattr(self, '_label_bboxes'):
            self._label_bboxes = []
        
        label_pos = self._find_optimal_label_position(pos, name, self._label_bboxes)
        
        # Add label
        text = self.dwg.text(name, insert=label_pos, 
                           font_size='14px', font_family='Carolingia, serif',
                           fill='#000000', text_anchor='start',
                           alignment_baseline='middle')
        self.dwg.add(text)
        
        # Store label bbox for future collision checks
        self._label_bboxes.append(self._get_text_bbox(name, label_pos))

    def add_river(self, points: List[Tuple[float, float]]):
        """Add a river following given points."""
        # Generate natural curve using midpoint displacement
        river_points = self._generate_terrain_path(points, roughness=0.8)
        
        # Create path data
        path_data = f'M {river_points[0][0]} {river_points[0][1]}'
        for point in river_points[1:]:
            path_data += f' L {point[0]} {point[1]}'
        
        # Draw river
        river = self.dwg.path(d=path_data, fill='none', 
                            stroke='#64b5f6', stroke_width=3, opacity=0.8)
        self.dwg.add(river)

    def add_compass_rose(self, position: Tuple[float, float], size: int = 40):
        """Add a decorative compass rose to the map.
        
        Args:
            position: Center position (x, y) for the compass rose
            size: Size of the compass rose in pixels
        """
        x, y = position
        radius = size / 2
        
        # Draw main circle
        self.dwg.add(self.dwg.circle(center=position, r=radius,
                                    fill='#f5f5f5', stroke='#424242', stroke_width=1))
        
        # Draw cardinal directions
        directions = ['N', 'E', 'S', 'W']
        points = [
            (x, y - radius + 10),  # North
            (x + radius - 10, y),   # East
            (x, y + radius - 10),   # South
            (x - radius + 10, y)    # West
        ]
        
        for direction, point in zip(directions, points):
            text = self.dwg.text(direction, insert=point,
                               font_size='10px', font_family='Carolingia, serif',
                               fill='#000000', text_anchor='middle',
                               alignment_baseline='middle')
            self.dwg.add(text)
        
        # Draw directional lines
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            start_x = x + (radius * 0.3) * math.cos(rad)
            start_y = y + (radius * 0.3) * math.sin(rad)
            end_x = x + (radius * 0.9) * math.cos(rad)
            end_y = y + (radius * 0.9) * math.sin(rad)
            
            # Main directions are thicker
            stroke_width = 2 if angle % 90 == 0 else 1
            line = self.dwg.line(start=(start_x, start_y),
                               end=(end_x, end_y),
                               stroke='#424242',
                               stroke_width=stroke_width)
            self.dwg.add(line)
        
        # Add decorative center point
        self.dwg.add(self.dwg.circle(center=position, r=2,
                                    fill='#424242', stroke='none'))


    def add_terrain_texture(self, region: List[Tuple[float, float]], terrain_type: str):
        """Add texture patterns for different terrain types.
        
        Args:
            region: List of points defining the region boundary
            terrain_type: Type of terrain (grassland, desert, mountain, forest, water)
        """
        # Create path data from region points
        if len(region) < 3:
            return  # Need at least 3 points for a polygon
            
        path_data = f'M {region[0][0]} {region[0][1]}'
        for point in region[1:]:
            path_data += f' L {point[0]} {point[1]}'
        path_data += ' Z'  # Close the path
        
        # Define terrain patterns
        patterns = {
            'grassland': {
                'fill': '#90a955',
                'pattern_size': 10,
                'pattern_type': 'dots'
            },
            'desert': {
                'fill': '#fad6a5',
                'pattern_size': 15,
                'pattern_type': 'waves'
            },
            'mountain': {
                'fill': '#9e9e9e',
                'pattern_size': 20,
                'pattern_type': 'triangles'
            },
            'forest': {
                'fill': '#2e7d32',
                'pattern_size': 12,
                'pattern_type': 'trees'
            },
            'water': {
                'fill': '#64b5f6',
                'pattern_size': 15,
                'pattern_type': 'waves'
            }
        }
        
        pattern = patterns.get(terrain_type, patterns['grassland'])
        
        # Create pattern definition
        pattern_id = f'pattern_{terrain_type}_{random.randint(1000, 9999)}'
        pattern_def = self.dwg.pattern(id=pattern_id, size=(pattern['pattern_size'], pattern['pattern_size']), 
                                     patternUnits='userSpaceOnUse')
        
        if pattern['pattern_type'] == 'dots':
            pattern_def.add(self.dwg.circle(center=(3, 3), r=1, 
                                          fill=pattern['fill'], opacity=0.5))
        elif pattern['pattern_type'] == 'waves':
            pattern_def.add(self.dwg.path(d=f'M 0 {pattern['pattern_size']/2} '
                                         f'Q {pattern['pattern_size']/2} 0, '
                                         f'{pattern['pattern_size']} {pattern['pattern_size']/2}',
                                         fill='none', stroke=pattern['fill'], 
                                         stroke_width=1, opacity=0.3))
        elif pattern['pattern_type'] == 'triangles':
            pattern_def.add(self.dwg.path(d=f'M 0 {pattern['pattern_size']} '
                                         f'L {pattern['pattern_size']/2} 0 '
                                         f'L {pattern['pattern_size']} {pattern['pattern_size']} Z',
                                         fill='none', stroke=pattern['fill'], 
                                         stroke_width=1, opacity=0.2))
        elif pattern['pattern_type'] == 'trees':
            pattern_def.add(self.dwg.path(d=f'M {pattern['pattern_size']/2} 0 '
                                         f'L {pattern['pattern_size']} {pattern['pattern_size']} '
                                         f'L 0 {pattern['pattern_size']} Z',
                                         fill=pattern['fill'], opacity=0.2))
        
        self.dwg.defs.add(pattern_def)
        
        # Draw the terrain region with pattern
        region_path = self.dwg.path(d=path_data)
        region_path.fill(f'url(#{pattern_id})')
        region_path.stroke(pattern['fill'], width=1)
        self.dwg.add(region_path)

    def add_legend(self, position: Tuple[float, float], features: Dict):
        """Add a map legend explaining symbols and terrain patterns.
        
        Args:
            position: Top-left position (x, y) for the legend
            features: Dictionary of features used in the map
        """
        x, y = position
        padding = 10
        line_height = 20
        symbol_width = 30
        current_y = y + padding
        
        # Create legend background
        legend_width = 180
        
        # Count number of items to determine height
        item_count = 0
        if features.get('terrains'):
            item_count += len(set(t['terrain_type'] for t in features['terrains']))
        if features.get('settlements'):
            item_count += 2  # city and town
        if features.get('mountains'):
            item_count += 1
        if features.get('rivers'):
            item_count += 1
        if features.get('forests'):
            item_count += 1
            
        legend_height = item_count * line_height + 2 * padding
        
        # Draw legend background
        self.dwg.add(self.dwg.rect(
            insert=(x, y),
            size=(legend_width, legend_height),
            fill='#ffffff',
            stroke='#424242',
            stroke_width=1,
            opacity=0.9,
            rx=5,  # Rounded corners
            ry=5
        ))
        
        # Add "Legend" title
        self.dwg.add(self.dwg.text(
            'Legend',
            insert=(x + legend_width/2, y + padding),
            font_size='14px',
            font_family='Carolingia, serif',
            fill='#000000',
            text_anchor='middle'
        ))
        current_y += line_height
        
        # Add terrain patterns
        if features.get('terrains'):
            terrain_types = set(t['terrain_type'] for t in features['terrains'])
            for terrain_type in terrain_types:
                # Draw sample terrain
                sample_region = [
                    (x + padding, current_y),
                    (x + padding + symbol_width, current_y),
                    (x + padding + symbol_width, current_y + line_height - 4),
                    (x + padding, current_y + line_height - 4)
                ]
                self.add_terrain_texture(sample_region, terrain_type)
                
                # Add label
                self.dwg.add(self.dwg.text(
                    terrain_type.title(),
                    insert=(x + padding + symbol_width + 10, current_y + line_height/2),
                    font_size='12px',
                    font_family='Carolingia, serif',
                    fill='#000000',
                    alignment_baseline='middle'
                ))
                current_y += line_height
        
        # Add settlement symbols
        if features.get('settlements'):
            # City
            self.dwg.add(self.dwg.circle(
                center=(x + padding + symbol_width/2, current_y + line_height/2),
                r=6,
                fill='#d32f2f',
                stroke='black',
                stroke_width=1
            ))
            self.dwg.add(self.dwg.text(
                'City',
                insert=(x + padding + symbol_width + 10, current_y + line_height/2),
                font_size='12px',
                font_family='Carolingia, serif',
                fill='#000000',
                alignment_baseline='middle'
            ))
            current_y += line_height
            
            # Town
            self.dwg.add(self.dwg.circle(
                center=(x + padding + symbol_width/2, current_y + line_height/2),
                r=4,
                fill='#f44336',
                stroke='black',
                stroke_width=1
            ))
            self.dwg.add(self.dwg.text(
                'Town',
                insert=(x + padding + symbol_width + 10, current_y + line_height/2),
                font_size='12px',
                font_family='Carolingia, serif',
                fill='#000000',
                alignment_baseline='middle'
            ))
            current_y += line_height
        
        # Add other symbols as needed (mountains, rivers, forests)
        if features.get('mountains'):
            # Draw small mountain symbol
            mountain_x = x + padding + symbol_width/2
            mountain_y = current_y + line_height - 4
            self.dwg.add(self.dwg.path(
                d=f'M {mountain_x-10} {mountain_y} L {mountain_x} {mountain_y-15} L {mountain_x+10} {mountain_y} Z',
                fill='#795548',
                stroke='#5d4037',
                stroke_width=1
            ))
            self.dwg.add(self.dwg.text(
                'Mountains',
                insert=(x + padding + symbol_width + 10, current_y + line_height/2),
                font_size='12px',
                font_family='Carolingia, serif',
                fill='#000000',
                alignment_baseline='middle'
            ))
            current_y += line_height
    
    def add_scale_bar(self, position: Tuple[float, float], scale_length: int = 100, units: str = 'leagues'):
        """Add a scale bar to the map.
        
        Args:
            position: Bottom-left position (x, y) for the scale bar
            scale_length: Length of the scale bar in pixels
            units: Units to display (e.g., 'leagues', 'miles')
        """
        x, y = position
        bar_height = 4
        tick_height = 8
        text_offset = 15
        
        # Draw the main bar
        self.main_group.add(self.dwg.rect(
            insert=(x, y - bar_height/2),
            size=(scale_length, bar_height),
            fill='#424242'
        ))
        
        # Draw tick marks
        segments = 4
        segment_length = scale_length / segments
        
        for i in range(segments + 1):
            tick_x = x + (i * segment_length)
            # Draw alternating black and white segments
            if i < segments:
                fill_color = '#ffffff' if i % 2 == 0 else '#424242'
                self.main_group.add(self.dwg.rect(
                    insert=(tick_x, y - bar_height/2),
                    size=(segment_length, bar_height),
                    fill=fill_color
                ))
            
            # Draw tick mark
            self.main_group.add(self.dwg.line(
                start=(tick_x, y - tick_height/2),
                end=(tick_x, y + tick_height/2),
                stroke='#424242',
                stroke_width=1
            ))
            
            # Add measurement text
            if i in [0, segments//2, segments]:
                measurement = i * (5 if units == 'leagues' else 10)
                self.main_group.add(self.dwg.text(
                    str(measurement),
                    insert=(tick_x, y + text_offset),
                    font_size='10px',
                    font_family='Carolingia, serif',
                    text_anchor='middle',
                    fill='#424242'
                ))
        
        # Add units label
        self.main_group.add(self.dwg.text(
            units.title(),
            insert=(x + scale_length/2, y + text_offset + 15),
            font_size='12px',
            font_family='Carolingia, serif',
            text_anchor='middle',
            fill='#424242'
        ))
    
    def add_border(self):
        """Add a decorative border in LOTR style."""
        margin = 20
        self.main_group.add(self.dwg.rect(
            insert=(margin, margin),
            size=(self.width - 2*margin, self.height - 2*margin),
            fill='none',
            stroke='#8d6e63',
            stroke_width=3
        ))
        
        # Add corner decorations
        corner_size = 30
        corners = [(margin, margin), (self.width-margin, margin),
                  (margin, self.height-margin), (self.width-margin, self.height-margin)]
        
        for x, y in corners:
            self.dwg.add(self.dwg.circle(center=(x, y), r=5,
                                       fill='#8d6e63', stroke='none'))

    def generate_map(self, features: Dict) -> str:
        """Generate a complete fantasy map with specified features."""
        # Add border first
        self.add_border()
        
        # Add compass rose
        self.add_compass_rose((self.width - 80, 80))
        
        # Add features based on the provided dictionary
        if 'mountains' in features:
            for mountain in features['mountains']:
                self.add_mountain_range(mountain['start'], mountain['end'],
                                     mountain.get('peaks', 5))
        
        if 'forests' in features:
            for forest in features['forests']:
                self.add_forest(forest['position'], forest.get('radius', 40))
        
        if 'rivers' in features:
            for river in features['rivers']:
                self.add_river(river['points'])
        
        if 'settlements' in features:
            for settlement in features['settlements']:
                self.add_settlement(settlement['position'], settlement['name'],
                                 settlement.get('size', 'town'))
        
        # Return the SVG as a string
        return self.dwg.tostring()
