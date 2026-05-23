from pydantic import BaseModel

class FuelCostRecordResponse(BaseModel):
    date: str
    amount: float
    fee: int