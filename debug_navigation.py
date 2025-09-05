#!/usr/bin/env python3
"""
Debug navigation functionality
"""

from app.features.navigation import get_walking_directions

def test_navigation():
    print("Testing navigation directly...")
    
    # Test with speech disabled
    result = get_walking_directions(destination="Hyderabad Central Mall", use_speech=False)
    print(f"Result: {result}")
    
    if result is None:
        print("Navigation returned None - checking why...")
    else:
        print("Navigation successful!")

if __name__ == "__main__":
    test_navigation()
