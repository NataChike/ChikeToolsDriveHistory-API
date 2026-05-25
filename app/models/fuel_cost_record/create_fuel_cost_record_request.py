from pydantic import BaseModel

class CreateFuelCostRecordRequest(BaseModel):
    amount: float
    fee: int
    date: str