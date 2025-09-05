from typing import Optional
import google.generativeai as genai
from app.core.utils_camera import capture_image
from app.core.utils_tts import speak
from app.core.config import GEMINI_API_KEY


def analyze_clothing(tmp_path: str = "clothing.jpg") -> Optional[str]:
    path = capture_image(tmp_path)
    return analyze_clothing_from_file(path)


def analyze_clothing_from_file(path: str) -> Optional[str]:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        uploaded_file = genai.upload_file(path, mime_type="image/jpeg")
        prompt = (
            "Describe the clothing in this image in one clear sentence, "
            "including the garment type(s), primary color(s), and notable patterns/details."
        )
        response = model.generate_content([prompt, uploaded_file])
        return response.text.strip()
    except Exception:
        return None


def speak_clothing():
    desc = analyze_clothing()
    if not desc:
        speak("Sorry, I couldn't identify your clothing.")
    else:
        speak(desc)


