from pydantic import BaseModel

class CreateOtherCostRecordRequest(BaseModel):
    costname: str
    cost: float
    date: str