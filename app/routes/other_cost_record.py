from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from app.dependencies.auth import get_current_user_id
from app.models.other_cost_record.create_other_cost_record_request import CreateOtherCostRecordRequest
from app.models.other_cost_record.other_cost_record_response import OtherCostRecordResponse
from app.services.other_cost_record_service import OtherCostRecordService

router = APIRouter(
    prefix="/api/drivehistory/other-cost-records",
    tags=["Other Cost Record"]
)

@router.get(
    "",
    response_model=List[OtherCostRecordResponse]
)
def list_other_cost_record(
        from_: str = Query(
        alias="from"
    ),

    to: str = Query(),
    user_id: str = Depends(
        get_current_user_id
    )
):
    return(OtherCostRecordService.
        find_other_cost_record(
            from_,
            to,
            user_id
        )
    )

@router.post(
    "",
)
def create_other_cost_record(
    request:CreateOtherCostRecordRequest,
    user_id: str = Depends(
        get_current_user_id
    )
):
    return (
        OtherCostRecordService
        .create_other_cost_record(
            request,
            user_id
        )
    )