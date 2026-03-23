from pydantic import BaseModel


class HealthResponse(BaseModel):
    success: bool = True
    service: str
    version: str
    environment: str
    status: str