from typing import Optional
from app.core.utils_camera import capture_image
from app.core.utils_tts import speak
from app.services.vision_helpers import detect_text


def read_text_from_camera(tmp_path: str = "read.jpg") -> Optional[str]:
    path = capture_image(tmp_path)
    return read_text_from_file(path)


def read_text_from_file(path: str) -> Optional[str]:
    text = detect_text(path)
    return text if text else None


def speak_read_text():
    text = read_text_from_camera()
    if not text:
        speak("Sorry, I couldn't read any text.")
    else:
        speak(text)


