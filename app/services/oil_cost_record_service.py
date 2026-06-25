from app.models.oil_cost_record.create_oil_cost_record_request import CreateOilCostRecordRequest
from app.repositories.oil_cost_record_repository import OilCostRecordRepository
from app.utils.date_util import get_next_month


class OilCostRecordService:

    @staticmethod
    def find_oil_cost_record(
        from_: str,
        to: str,
        user_id: str
    ):
        to = get_next_month(to)
        response = (
            OilCostRecordRepository
            .find_by_user_id(from_, to, user_id)
        )

        return response.json()

    @staticmethod
    def create_oil_cost_record(
        request: CreateOilCostRecordRequest,
        user_id: str
    ):
        
        body = {
            "fee":
                request.fee,
            "date":
                request.date,
            "user_id":
                user_id
        }

        response = (
            OilCostRecordRepository
            .create(body)
        )

        return response.json()