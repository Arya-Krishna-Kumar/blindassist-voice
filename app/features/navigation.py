import requests
import webbrowser
from typing import Optional, Tuple
from app.core.config import GOOGLE_MAPS_API_KEY
from app.core.utils_tts import speak
from app.core.gps_utils import get_current_location, format_location_for_maps





def get_walking_directions(origin: str = None, destination: str = None, use_speech: bool = True) -> Optional[str]:
    """
    Get walking directions with GPS support.
    
    Args:
        origin: Starting location (optional if GPS is used)
        destination: Destination address
        use_speech: Whether to use speech output (default True)
    
    Returns:
        Directions text or None if failed
    """
    print(f"Navigation request - Origin: {origin}, Destination: {destination}")
    
    # Try to get current location from GPS/IP
    current_location = get_current_location()
    print(f"Current location detected: {current_location}")
    
    if current_location:
        # Use GPS coordinates
        origin = format_location_for_maps(current_location[0], current_location[1])
        print(f"Using GPS origin: {origin}")
        if use_speech:
            speak("Using your current location as starting point.")
    elif not origin:
        print("No GPS location and no origin provided")
        if use_speech:
            speak("Unable to detect your current location. Please provide your starting address.")
        return None
    
    if not destination:
        print("No destination provided")
        if use_speech:
            speak("Please provide a destination address.")
        return None
    
    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": origin,
        "destination": destination,
        "mode": "walking",
        "key": GOOGLE_MAPS_API_KEY,
    }
    
    print(f"Making request to Google Maps API with params: {params}")
    
    try:
        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()
        print(f"Google Maps API response status: {data.get('status')}")
    except Exception as e:
        print(f"Error making request to Google Maps API: {e}")
        if use_speech:
            speak(f"Error getting directions: {str(e)}")
        return None

    if data.get("status") != "OK":
        error_msg = data.get("error_message", "Unknown error")
        status = data.get("status", "UNKNOWN_ERROR")
        print(f"Google Maps API error - Status: {status}, Message: {error_msg}")
        
        if status == "ZERO_RESULTS":
            # Check if this might be due to distance
            if current_location:
                # Calculate rough distance (very approximate)
                import math
                lat1, lon1 = current_location
                # Try to get destination coordinates
                from app.core.gps_utils import get_location_from_google_geocoding
                dest_coords = get_location_from_google_geocoding(destination)
                if dest_coords:
                    lat2, lon2 = dest_coords
                    # Rough distance calculation
                    distance = math.sqrt((lat2-lat1)**2 + (lon2-lon1)**2) * 111  # km
                    if distance > 50:  # If more than 50km
                        error_msg = f"The destination '{destination}' is too far for walking directions. Please try a nearby location or use public transportation."
                    else:
                        error_msg = f"Could not find a walking route to {destination}. Please try a more specific address."
                else:
                    error_msg = f"Could not find a walking route to {destination}. Please try a more specific address."
            else:
                error_msg = f"Could not find a walking route to {destination}. Please try a more specific address."
        elif status == "NOT_FOUND":
            error_msg = f"Could not find the destination '{destination}'. Please check the address."
        elif status == "REQUEST_DENIED":
            error_msg = "Navigation service is not available. Please check your internet connection."
        else:
            error_msg = f"Could not get directions: {error_msg}"
        
        if use_speech:
            speak(error_msg)
        return None

    route = data["routes"][0]
    leg = route["legs"][0]
    steps = leg.get("steps", [])
    
    # Get total distance and duration
    total_distance = leg.get("distance", {}).get("text", "")
    total_duration = leg.get("duration", {}).get("text", "")

    instructions = []
    for step in steps:
        html = step.get("html_instructions", "")
        text = _strip_html(html)
        dist = step.get("distance", {}).get("text", "")
        if text:
            if dist:
                instructions.append(f"{text}. For {dist}.")
            else:
                instructions.append(f"{text}.")
    
    if not instructions:
        print("No walking directions found in response")
        if use_speech:
            speak("No walking directions found for this route.")
        return None
    
    # Create a more user-friendly response
    summary = " ".join(instructions[:5])  # Limit to first 5 steps for brevity
    if len(instructions) > 5:
        summary += f" And {len(instructions) - 5} more steps."
    
    result = f"Route found to {destination}. Total distance: {total_distance}, estimated time: {total_duration}. {summary}"
    print(f"Navigation successful: {result}")
    
    return result


def start_real_time_tracking(destination: str):
    """
    Start real-time navigation tracking.
    Opens Google Maps in browser for live navigation.
    """
    if not destination:
        speak("Please provide a destination address for tracking.")
        return
    
    # Try to get current location
    current_location = get_current_location()
    
    if current_location:
        # Use GPS coordinates
        origin = format_location_for_maps(current_location[0], current_location[1])
        tracking_url = f"https://www.google.com/maps/dir/{origin}/{destination}/"
    else:
        # Use destination only (Google Maps will use current location)
        tracking_url = f"https://www.google.com/maps/dir//{destination}/"
    
    try:
        webbrowser.open(tracking_url)
        speak(f"Opening real-time navigation to {destination}. Google Maps will use your current location for live tracking.")
    except Exception as e:
        speak(f"Could not open navigation: {str(e)}")


def _strip_html(html: str) -> str:
    import re
    text = re.sub(r"<div.*?>|</div>", " ", html)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


