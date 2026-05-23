from pydantic import BaseModel

class PlaceRecordResponse(BaseModel):
    id: int
    placename: str
    address: str
    prefecture: str
    latitude: float
    longitude: float
    date: str