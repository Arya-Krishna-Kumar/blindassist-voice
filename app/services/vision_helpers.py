import base64
import json
import pathlib
import requests
from typing import Any, Dict, List, Optional

from app.core.config import GOOGLE_VISION_API_KEY


VISION_ENDPOINT = (
    "https://vision.googleapis.com/v1/images:annotate?key=" + GOOGLE_VISION_API_KEY
)


def _load_image_b64(image_path: str) -> str:
    path = pathlib.Path(image_path)
    data = path.read_bytes()
    return base64.b64encode(data).decode("utf-8")


def _annotate(requests_payload: List[Dict[str, Any]]) -> Dict[str, Any]:
    body = {"requests": requests_payload}
    resp = requests.post(VISION_ENDPOINT, json=body, timeout=30)
    resp.raise_for_status()
    return resp.json()


def detect_text(image_path: str, hint_language_codes: Optional[List[str]] = None) -> str:
    image_b64 = _load_image_b64(image_path)
    text_detection_feature = {"type": "TEXT_DETECTION"}
    image_context = None
    if hint_language_codes:
        image_context = {"languageHints": hint_language_codes}
    payload = [
        {
            "image": {"content": image_b64},
            "features": [text_detection_feature],
            **({"imageContext": image_context} if image_context else {}),
        }
    ]
    data = _annotate(payload)
    full_text = data["responses"][0].get("fullTextAnnotation", {}).get("text", "")
    if not full_text:
        text_anns = data["responses"][0].get("textAnnotations", [])
        if text_anns:
            full_text = text_anns[0].get("description", "")
    return full_text.strip()


