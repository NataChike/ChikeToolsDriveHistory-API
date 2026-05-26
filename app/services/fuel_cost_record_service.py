from app.utils.date_util import get_next_month
from app.models.fuel_cost_record.create_fuel_cost_record_request import CreateFuelCostRecordRequest
from app.repositories.fuel_cost_record_repository import FuelCostRecordRepository


class FuelCostRecordService:

    @staticmethod
    def find_fuel_cost_record(
        from_: str,
        to: str,
        user_id: str
    ):
        to = get_next_month(to)
        response = (
            FuelCostRecordRepository
            .find_by_user_id(from_, to, user_id)
        )

        return response.json()

    @staticmethod
    def create_fuel_cost_record(
        request: CreateFuelCostRecordRequest,
        user_id: str
    ):
        
        body = {
            "amount":
                request.amount,
            "fee":
                request.fee,
            "date":
                request.date,
            "user_id":
                user_id
        }

        response = (
            FuelCostRecordRepository
            .create(body)
        )

        return response.json()