from pydantic import BaseModel

class OtherCostRecordResponse(BaseModel):
    costname: str
    cost: float
    date: str