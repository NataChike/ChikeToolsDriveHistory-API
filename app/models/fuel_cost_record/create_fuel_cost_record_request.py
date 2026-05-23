from pydantic import BaseModel

class CreateFuelCostRecordRequest(BaseModel):
    ammount: float
    fee: int
    date: str