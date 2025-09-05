import requests
import json
from typing import Optional, Tuple
from .config import GOOGLE_MAPS_API_KEY


def get_location_from_ip() -> Optional[Tuple[float, float]]:
    """
    Get approximate location from IP address as a fallback.
    This is less accurate than GPS but can work when GPS is not available.
    """
    try:
        # Using ipapi.co for IP-based geolocation
        response = requests.get('https://ipapi.co/json/', timeout=10)
        if response.status_code == 200:
            data = response.json()
            lat = data.get('latitude')
            lon = data.get('longitude')
            if lat and lon:
                return (float(lat), float(lon))
    except Exception:
        pass
    return None


def get_location_from_google_geocoding(address: str) -> Optional[Tuple[float, float]]:
    """
    Get coordinates from address using Google Geocoding API.
    """
    try:
        url = "https://maps.googleapis.com/maps/api/geocode/json"
        params = {
            "address": address,
            "key": GOOGLE_MAPS_API_KEY
        }
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "OK" and data.get("results"):
                location = data["results"][0]["geometry"]["location"]
                return (location["lat"], location["lng"])
    except Exception:
        pass
    return None


def get_current_location() -> Optional[Tuple[float, float]]:
    """
    Get current location using available methods.
    Priority: GPS > IP-based location > None
    
    Returns:
        Tuple of (latitude, longitude) or None if not available
    """
    # Try IP-based location
    location = get_location_from_ip()
    if location:
        return location
    
    # If unavailable, return None so frontend can ask for origin
    return None


def format_location_for_maps(lat: float, lon: float) -> str:
    """
    Format coordinates for Google Maps API.
    """
    return f"{lat},{lon}"


def get_address_from_coordinates(lat: float, lon: float) -> Optional[str]:
    """
    Get address from coordinates using reverse geocoding.
    """
    try:
        url = "https://maps.googleapis.com/maps/api/geocode/json"
        params = {
            "latlng": f"{lat},{lon}",
            "key": GOOGLE_MAPS_API_KEY
        }
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "OK" and data.get("results"):
                return data["results"][0]["formatted_address"]
    except Exception:
        pass
    return None
