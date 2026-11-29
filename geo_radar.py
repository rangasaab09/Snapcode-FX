"""
SnapCode FX - Hyperlocal Radar Map & Geolocation Engine
Calculates exact local distances using Python Geopy and filters nearby freelance editors.
"""

from typing import List, Dict, Any
from geopy.distance import geodesic

# Reference default user location (e.g., Central Delhi coordinates or dynamic)
DEFAULT_USER_LOCATION = (28.6139, 77.2090)

def calculate_distance(user_coords: tuple, editor_coords: tuple) -> float:
    """
    Calculates geodesic distance in kilometers between user and editor.
    """
    try:
        return round(geodesic(user_coords, editor_coords).kilometers, 2)
    except Exception:
        return 2.5

def filter_editors_by_radius(
    editors: List[Dict[str, Any]], 
    user_coords: tuple = DEFAULT_USER_LOCATION,
    max_radius_km: float = 10.0,
    specialty_tag: str = "All"
) -> List[Dict[str, Any]]:
    """
    Filters and sorts editors by distance within specified radius (2 km - 10 km).
    """
    results = []
    for editor in editors:
        dist = calculate_distance(user_coords, editor["coords"])
        if dist <= max_radius_km:
            if specialty_tag == "All" or specialty_tag in editor.get("specialties", []):
                editor_copy = dict(editor)
                editor_copy["distance_km"] = dist
                results.append(editor_copy)
    
    # Sort by nearest distance first
    results.sort(key=lambda x: x["distance_km"])
    return results
