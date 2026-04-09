def extract_frame_metadata(frame_data: str) -> dict:
    return {
        "received": bool(frame_data),
        "size": len(frame_data or ""),
        "format": "base64-simulado"
    }
