from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from app.dependencies.auth import get_current_user_id
from app.models.fuel_cost_record.create_fuel_cost_record_request import CreateFuelCostRecordRequest
from app.models.fuel_cost_record.fuel_cost_record_response import FuelCostRecordResponse
from app.services.fuel_cost_record_service import FuelCostRecordService

router = APIRouter(
    prefix="/api/drivehistory/fuel-cost-records",
    tags=["Fuel Cost Record"]
)

@router.get(
    "",
    response_model=List[FuelCostRecordResponse]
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
    return(FuelCostRecordService.
        find_fuel_cost_record(
            from_,
            to,
            user_id
        )
    )

@router.post(
    "",
)
def create_fuel_cost_record(
    request:CreateFuelCostRecordRequest,
    user_id: str = Depends(
        get_current_user_id
    )
):
    return (
        FuelCostRecordService
        .create_fuel_cost_record(
            request,
            user_id
        )
    )