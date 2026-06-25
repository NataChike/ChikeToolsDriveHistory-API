from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from app.dependencies.auth import get_current_user_id
from app.models.oil_cost_record.create_oil_cost_record_request import CreateOilCostRecordRequest
from app.models.oil_cost_record.oil_cost_record_response import OilCostRecordResponse
from app.services.oil_cost_record_service import OilCostRecordService

router = APIRouter(
    prefix="/api/drivehistory/oil-cost-records",
    tags=["Oil Cost Record"]
)

@router.get(
    "",
    response_model=List[OilCostRecordResponse]
)
def list_fuel_cost_record(
        from_: str = Query(
        alias="from"
    ),

    to: str = Query(),
    user_id: str = Depends(
        get_current_user_id
    )
):
    return(OilCostRecordService.
        find_oil_cost_record(
            from_,
            to,
            user_id
        )
    )

@router.post(
    "",
)
def create_oil_cost_record(
    request:CreateOilCostRecordRequest,
    user_id: str = Depends(
        get_current_user_id
    )
):
    return (
        OilCostRecordService
        .create_oil_cost_record(
            request,
            user_id
        )
    )