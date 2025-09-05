import os
import tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

# Only import the working modules
from app.features.weather import get_weather_by_city
from app.features.navigation import get_walking_directions

app = FastAPI(title="BlindAssist API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/weather")
def weather(city: str) -> dict:
    if not city:
        raise HTTPException(status_code=400, detail="city is required")
    
    print(f"Weather request for city: {city}")
    text = get_weather_by_city(city)
    print(f"Weather response: {text}")
    
    return {"result": text}


@app.get("/navigate")
def navigate(destination: str, origin: str = None) -> dict:
    if not destination:
        raise HTTPException(status_code=400, detail="destination is required")
    text = get_walking_directions(origin, destination, use_speech=False)
    if not text:
        raise HTTPException(status_code=404, detail="No route found")
    return {"result": text}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
