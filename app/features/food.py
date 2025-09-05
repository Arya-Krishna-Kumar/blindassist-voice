import base64
import requests
from typing import Optional
from app.core.utils_camera import capture_image
from app.core.utils_tts import speak
from app.core.config import GEMINI_API_KEY


GEMINI_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"


def describe_food_from_camera(tmp_path: str = "food.jpg") -> Optional[str]:
    path = capture_image(tmp_path)
    return describe_food_from_file(path)


def describe_food_from_file(path: str) -> Optional[str]:
    with open(path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")

    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}
    body = {
        "contents": [
            {
                "parts": [
                    {"text": "Identify the food in the image and describe it briefly."},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg",
                            "data": img_b64,
                        }
                    },
                ]
            }
        ]
    }
    try:
        resp = requests.post(GEMINI_ENDPOINT, headers=headers, params=params, json=body, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        return text
    except Exception:
        return None


def speak_food_description():
    desc = describe_food_from_camera()
    if not desc:
        speak("Sorry, I couldn't identify the food.")
    else:
        speak(desc)


