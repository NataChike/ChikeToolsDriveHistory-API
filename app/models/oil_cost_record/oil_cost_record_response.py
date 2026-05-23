from pydantic import BaseModel

class OilCostRecordResponse(BaseModel):
    date: str
    fee: int