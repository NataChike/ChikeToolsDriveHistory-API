from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from app.dependencies.auth import get_current_user_id
from app.models.place_record.create_place_record_request import CreatePlaceRecordRequest
from app.models.place_record.place_record_response import PlaceRecordResponse
from app.services.place_record_service import PlaceRecordService

router = APIRouter(
    prefix="/api/drive-record/place-records",
    tags=["Place Record"]
)

@router.get(
    "",
    response_model=List[PlaceRecordResponse]
)
def list_place_record(
        from_: str = Query(
        alias="from"
    ),

    to: str = Query(),
    user_id: str = Depends(
        get_current_user_id
    )
):
    return(PlaceRecordService.
        find_place_record(
            from_,
            to,
            user_id
        )
    )

@router.get(
    "",
    response_model=List[PlaceRecordResponse]
)
def list_place_record_by_prefecture(
        from_: str = Query(
        alias="from"
    ),

    to: str = Query(),
    prefecture: str = Query(),
    user_id: str = Depends(
        get_current_user_id
    )
):
    return(PlaceRecordService.
        find_place_record_by_prefecture(
            from_,
            to,
            prefecture,
            user_id
        )
    )

@router.post(
    "",
)
def create_place_record(
    request:CreatePlaceRecordRequest,
    user_id: str = Depends(
        get_current_user_id
    )
):
    return (
        PlaceRecordService
        .create_place_record(
            request,
            user_id
        )
    )