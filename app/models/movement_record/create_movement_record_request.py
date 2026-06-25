from pydantic import BaseModel, Field

class CreateMovementRecordRequest(BaseModel):
    mileage: float
    afe: float
    year_month: str