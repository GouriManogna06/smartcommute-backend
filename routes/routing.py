from fastapi import APIRouter, HTTPException
import requests

router = APIRouter()

# Mock coordinates for Hyderabad for testing
COORDS = {
    "secunderabad": (17.4399, 78.4983),
    "kukatpally": (17.4933, 78.3997),
    "gachibowli": (17.4401, 78.3489),
    "miyapur": (17.4967, 78.3578),
    "raheja mindspace": (17.4483, 78.3915)
}

def get_coords(place: str):
    place = place.lower().strip()
    if place in COORDS:
        return COORDS[place]
    raise HTTPException(status_code=400, detail=f"Unknown location: {place}")

# -----------------------------
# MAIN ROUTE API
# -----------------------------
@router.get("/route")
def get_route(source: str, destination: str):
    try:
        src_lat, src_lon = get_coords(source)
        dst_lat, dst_lon = get_coords(destination)

        # Simple mock path (no external APIs needed)
        route = {
            "points": [
                {"lat": src_lat, "lon": src_lon},
                {"lat": (src_lat + dst_lat) / 2, "lon": (src_lon + dst_lon) / 2},
                {"lat": dst_lat, "lon": dst_lon}
            ],
            "distance_km": round(((abs(src_lat - dst_lat) + abs(src_lon - dst_lon)) * 111), 2),
            "hazards": 1,
            "safety_score": 70
        }

        return route

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
