import uuid

from app.models.oil_cost_record.create_oil_cost_record_request import CreateOilCostRecordRequest
from app.repositories.oil_cost_record_repository import OilCostRecordRepository


class OilCostRecordService:

    @staticmethod
    def find_oil_cost_record(
        from_: str,
        to: str,
        user_id: str
    ):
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
            "id":
                str(uuid.uuid4()),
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