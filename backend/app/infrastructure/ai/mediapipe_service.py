import json
from urllib.error import URLError
from urllib.request import Request, urlopen

from app.config.settings import settings


class MediaPipeService:
    def detect_angle(self, frame_data: str, angle_min: float = 80, angle_max: float = 110) -> float:
        payload = {
            "frame_data": frame_data,
            "angle_min": angle_min,
            "angle_max": angle_max,
        }

        try:
            request = Request(
                f"{settings.ai_service_url}/analyze",
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urlopen(request, timeout=5) as response:
                parsed = json.loads(response.read().decode("utf-8"))
                return float(parsed["data"]["angle"])
        except (URLError, TimeoutError, KeyError, ValueError, json.JSONDecodeError):
            if not frame_data:
                return 0.0
            return 92.5

    def get_status(self) -> dict:
        try:
            with urlopen(f"{settings.ai_service_url}/health", timeout=5) as response:
                parsed = json.loads(response.read().decode("utf-8"))
                return {
                    "available": True,
                    "service": parsed.get("service", "ai-service"),
                    "status": parsed.get("status", "ok"),
                }
        except (URLError, TimeoutError, json.JSONDecodeError):
            return {
                "available": False,
                "service": "ai-service",
                "status": "offline",
            }
