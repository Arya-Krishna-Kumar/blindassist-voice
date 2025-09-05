import google.generativeai as genai
from typing import Optional
from app.core.utils_camera import capture_image
from app.core.utils_tts import speak
from app.core.config import GEMINI_API_KEY


def describe_scene(tmp_path: str = "scene.jpg") -> Optional[str]:
    path = capture_image(tmp_path)
    return describe_scene_from_file(path)


def describe_scene_from_file(path: str) -> Optional[str]:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        uploaded_file = genai.upload_file(path, mime_type="image/jpeg")
        prompt = "Describe the scene in this image in one clear sentence."
        response = model.generate_content([prompt, uploaded_file])
        return response.text.strip()
    except Exception:
        return None


def speak_scene_description():
    text = describe_scene()
    if not text:
        speak("Sorry, I couldn't understand the scene.")
    else:
        speak(text)


