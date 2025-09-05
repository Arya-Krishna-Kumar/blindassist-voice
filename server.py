import os
import tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

from app.features.weather import get_weather_by_city
from app.features.navigation import get_walking_directions
from app.features.food import describe_food_from_file
from app.features.clothing import analyze_clothing_from_file
from app.features.scene_description import describe_scene_from_file
from app.features.read import read_text_from_file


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
    text = get_walking_directions(origin, destination)
    if not text:
        raise HTTPException(status_code=404, detail="No route found")
    return {"result": text}


def _save_upload_to_temp(upload: UploadFile) -> str:
    suffix = os.path.splitext(upload.filename or "uploaded.jpg")[1] or ".jpg"
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    with open(path, "wb") as f:
        f.write(upload.file.read())
    return path


@app.post("/food")
async def food(file: Optional[UploadFile] = File(None)) -> dict:
    if file is None:
        raise HTTPException(status_code=400, detail="image file is required")
    path = _save_upload_to_temp(file)
    try:
        text = describe_food_from_file(path)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
    if not text:
        raise HTTPException(status_code=422, detail="Could not identify food")
    return {"result": text}


@app.post("/clothing")
async def clothing(file: Optional[UploadFile] = File(None)) -> dict:
    if file is None:
        raise HTTPException(status_code=400, detail="image file is required")
    path = _save_upload_to_temp(file)
    try:
        text = analyze_clothing_from_file(path)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
    if not text:
        raise HTTPException(status_code=422, detail="Could not analyze clothing")
    return {"result": text}


@app.post("/scene")
async def scene(file: Optional[UploadFile] = File(None)) -> dict:
    if file is None:
        raise HTTPException(status_code=400, detail="image file is required")
    path = _save_upload_to_temp(file)
    try:
        text = describe_scene_from_file(path)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
    if not text:
        raise HTTPException(status_code=422, detail="Could not describe scene")
    return {"result": text}


@app.post("/read")
async def read(file: Optional[UploadFile] = File(None)) -> dict:
    if file is None:
        raise HTTPException(status_code=400, detail="image file is required")
    path = _save_upload_to_temp(file)
    try:
        text = read_text_from_file(path)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
    if not text:
        raise HTTPException(status_code=422, detail="No text found")
    return {"result": text}


