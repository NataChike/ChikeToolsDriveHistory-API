from pydantic import BaseModel

class CreateOilCostRecordRequest(BaseModel):
    fee: int
    date: str