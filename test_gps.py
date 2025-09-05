#!/usr/bin/env python3
"""
Test GPS functionality
"""

from app.core.gps_utils import get_current_location, get_location_from_ip
from app.features.navigation import get_walking_directions

def test_gps():
    print("Testing GPS functionality...")
    
    # Test IP-based location
    print("\n1. Testing IP-based location:")
    location = get_location_from_ip()
    print(f"IP location: {location}")
    
    # Test current location
    print("\n2. Testing current location:")
    current = get_current_location()
    print(f"Current location: {current}")
    
    # Test navigation
    print("\n3. Testing navigation:")
    result = get_walking_directions(destination="Central Park, New York")
    print(f"Navigation result: {result}")

if __name__ == "__main__":
    test_gps()
