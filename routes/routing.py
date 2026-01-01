from fastapi import APIRouter, HTTPException, Query
import requests

router = APIRouter()

# -----------------------------------------
# Step 1: Convert place names to coordinates
# -----------------------------------------
def geocode_location(place: str):
    try:
        url = f"https://nominatim.openstreetmap.org/search?q={place}&format=json&limit=1"
        resp = requests.get(url, headers={"User-Agent": "SmartCommute/1.0"})
        data = resp.json()

        if not data:
            return None

        return float(data[0]["lat"]), float(data[0]["lon"])
    except:
        return None


# -----------------------------------------
# Step 2: Fetch route from OSRM
# -----------------------------------------
def fetch_route(lat1, lon1, lat2, lon2):
    try:
        url = (
            f"http://router.project-osrm.org/route/v1/driving/"
            f"{lon1},{lat1};{lon2},{lat2}?overview=full&geometries=geojson"
        )

        resp = requests.get(url)
        data = resp.json()

        if "routes" not in data:
            return None

        coords = data["routes"][0]["geometry"]["coordinates"]

        # OSRM returns [lon, lat] → convert to [lat, lon]
        polyline = [[c[1], c[0]] for c in coords]

        return polyline
    except:
        return None


# -----------------------------------------
# FINAL API ENDPOINT
# -----------------------------------------
@router.get("/route")
def get_route(source: str = Query(...), destination: str = Query(...)):
    # Convert names to coordinates
    src = geocode_location(source)
    dst = geocode_location(destination)

    if not src or not dst:
        raise HTTPException(status_code=404, detail="Location not found")

    src_lat, src_lon = src
    dst_lat, dst_lon = dst

    # Get route polyline
    polyline = fetch_route(src_lat, src_lon, dst_lat, dst_lon)

    if not polyline:
        raise HTTPException(status_code=500, detail="Route not available")

    # Dummy AI safety scores (your model can replace this later)
    hazards = 2
    ai_risk = 1
    safety_score = 85

    return {
        "polyline": polyline,
        "hazards": hazards,
        "ai_risk": ai_risk,
        "safety_score": safety_score,
    }
