#!/usr/bin/env python3
"""
Test script for navigation functionality
"""

import requests
import json

def test_navigation():
    """Test the navigation endpoint"""
    try:
        # Test with a more reasonable destination
        print("Testing navigation to a nearby location...")
        response = requests.get("http://localhost:8000/navigate?destination=Hyderabad Central Mall")
        print(f"Status: {response.status_code}")
        print(f"Response headers: {response.headers}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Success! Response: {data['result']}")
        else:
            print(f"Error response: {response.text}")
            try:
                error_data = response.json()
                print(f"Error detail: {error_data.get('detail', 'No detail')}")
            except:
                print("Could not parse error response as JSON")
                
    except requests.exceptions.ConnectionError:
        print("Connection error: Make sure the server is running on localhost:8000")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    test_navigation()
