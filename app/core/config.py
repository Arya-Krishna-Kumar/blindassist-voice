import os

# Prefer environment variables; fall back to provided constants for convenience during setup
GOOGLE_VISION_API_KEY = os.getenv(
    "GOOGLE_VISION_API_KEY",
    "AIzaSyCtoNR1YDBAKnS6TLm0hX4DhpRJxaiLrv0",
)

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY",
    "AIzaSyAy6EVRTgKxAbRNhPWU-ev8UmSWjfYclZs",
)

OPENWEATHER_API_KEY = os.getenv(
    "OPENWEATHER_API_KEY",
    "1f63284b02737cf732d42847e87a8917",
)

GOOGLE_MAPS_API_KEY = os.getenv(
    "GOOGLE_MAPS_API_KEY",
    "AIzaSyCtoNR1YDBAKnS6TLm0hX4DhpRJxaiLrv0",
)

# Timeouts and defaults
DEFAULT_LISTEN_TIMEOUT_SEC = 4
DEFAULT_PHRASE_TIME_LIMIT_SEC = 6


