from fastapi import APIRouter
import requests

router = APIRouter()

@router.get("/navigate")
def navigation(
    src_lat: float,
    src_lon: float,
    dst_lat: float,
    dst_lon: float
):

    url = (
        f"http://router.project-osrm.org/route/v1/driving/"
        f"{src_lon},{src_lat};{dst_lon},{dst_lat}"
        "?overview=full&geometries=geojson&steps=true"
    )

    response = requests.get(url)
    data = response.json()

    if "routes" not in data or len(data["routes"]) == 0:
        return {"error": "Navigation route not found"}

    route = data["routes"][0]

    steps = []
    for leg in route["legs"]:
        for step in leg["steps"]:
            steps.append({
                "instruction": step["maneuver"].get("instruction", ""),
                "maneuver": step["maneuver"].get("type", ""),
                "modifier": step["maneuver"].get("modifier", ""),
                "distance": step.get("distance", 0),
                "duration": step.get("duration", 0),
                "location": step["maneuver"]["location"],
                "geometry": step["geometry"]["coordinates"]
            })

    # Convert OSRM [lon, lat] → [lat, lon]
    polyline = [
        [coord[1], coord[0]]
        for coord in route["geometry"]["coordinates"]
    ]

    return {
        "route": polyline,
        "steps": steps,
        "total_distance": route.get("distance", 0),
        "total_duration": route.get("duration", 0)
    }
