from pydantic import BaseModel, Field

class CreateMovementRecordRequest(BaseModel):
    year_month: str
    mileage: float
    afe: float