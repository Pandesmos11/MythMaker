import requests
import webbrowser
import tempfile
import os

# Test data for a Middle-earth inspired map
test_data = {
    "width": 800,
    "height": 600,
    "include_compass": True,  # Enable compass rose
    "features": [
        {
            "type": "terrain",
            "points": [[50, 50], [350, 50], [350, 250], [50, 250]],
            "terrain_type": "mountain",
            "name": "Misty Mountain Range"
        },
        {
            "type": "terrain",
            "points": [[400, 100], [700, 100], [700, 500], [400, 500]],
            "terrain_type": "forest",
            "name": "Mirkwood Forest"
        },
        {
            "type": "mountain",
            "start": [100, 100],
            "end": [300, 150],
            "peaks": 6,
            "name": "Misty Mountains"
        },
        {
            "type": "forest",
            "position": [400, 300],
            "radius": 50,
            "name": "Mirkwood"
        },
        {
            "type": "settlement",
            "position": [200, 400],
            "name": "Rivendell",
            "size": "city"
        },
        {
            "type": "settlement",
            "position": [180, 380],
            "name": "East Gate",
            "size": "town"
        },
        {
            "type": "settlement",
            "position": [220, 420],
            "name": "West Haven",
            "size": "town"
        },
        {
            "type": "settlement",
            "position": [450, 300],
            "name": "Woodland Realm",
            "size": "city"
        },
        {
            "type": "river",
            "points": [[150, 150], [200, 300], [250, 450]],
            "name": "Anduin"
        },
        {
            "type": "compass",
            "size": "45"
            # Position will be automatically set to bottom right
        }
    ]
}

# Send request to generate map
response = requests.post('http://localhost:8000/api/generate/map', json=test_data)

if response.status_code == 200:
    # Save the SVG content to a file in the project directory
    output_path = 'test_map.svg'
    with open(output_path, 'wb') as f:
        f.write(response.content)
    
    # Open the SVG in the default browser
    print(f"Map saved to {output_path}")
    # Try to open with the system's default application
    if os.sys.platform == 'darwin':  # macOS
        os.system(f'open {output_path}')
    elif os.sys.platform == 'linux':
        os.system(f'xdg-open {output_path}')
    elif os.sys.platform == 'win32':
        os.system(f'start {output_path}')
else:
    print(f"Error: {response.status_code}")
    print(response.text)
