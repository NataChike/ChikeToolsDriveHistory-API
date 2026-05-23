from pydantic import BaseModel

class MovementRecordResponse(BaseModel):
    year_month: str
    mileage: float
    afe: float