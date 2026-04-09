def require_fields(payload: dict, fields: list[str]) -> list[str]:
    return [field for field in fields if not payload.get(field)]
