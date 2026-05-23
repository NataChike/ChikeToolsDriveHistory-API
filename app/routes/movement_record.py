from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query
from typing import List

from app.models.movement_record.create_movement_record_request import CreateMovementRecordRequest
from app.models.movement_record.movement_record_response import MovementRecordResponse
from app.services.movement_record_service import MovementRecordService
from app.dependencies.auth import (
    get_current_user_id
)

router = APIRouter(
    prefix="/api/drivehistory/movement-records",
    tags=["Movement Record"]
)

@router.get(
    "",
    response_model=List[MovementRecordResponse]
)
def list_movement_record(
        from_: str = Query(
        alias="from"
    ),

    to: str = Query(),
    user_id: str = Depends(
        get_current_user_id
    )
):
    return(MovementRecordService.
        find_movement_record(
            from_,
            to,
            user_id
        )
    ) 

@router.post(
    "",
)
def create_movement_record(
    request:CreateMovementRecordRequest,
    user_id: str = Depends(
        get_current_user_id
    )
):
    return (
        MovementRecordService
        .create_movement_record(
            request,
            user_id
        )
    )