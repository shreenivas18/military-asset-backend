from uuid import UUID
from datetime import date, datetime

def serialize_payload(data: dict) -> dict:
    serialized = {}

    for key, value in data.items():
        if isinstance(value, UUID):
            serialized[key] = str(value)
        elif isinstance(value, (date, datetime)):
            serialized[key] = value.isoformat()
        else:
            serialized[key] = value

    return serialized
