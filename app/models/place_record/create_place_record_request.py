from pydantic import BaseModel

class CreatePlaceRecordRequest(BaseModel):
    placename: str
    address: str
    prefecture: str
    latitude: float
    longitude: float
    date: str