import uuid

from app.models.other_cost_record.create_other_cost_record_request import CreateOtherCostRecordRequest
from app.repositories.other_cost_record_repository import OtherCostRecordRepository



class OtherCostRecordService:

    @staticmethod
    def find_other_cost_record(
        from_: str,
        to: str,
        user_id: str
    ):
        response = (
            OtherCostRecordRepository
            .find_by_user_id(from_, to, user_id)
        )

        return response.json()

    @staticmethod
    def create_other_cost_record(
        request: CreateOtherCostRecordRequest,
        user_id: str
    ):
        
        body = {
            "id":
                str(uuid.uuid4()),
            "costname":
                request.costname,
            "cost":
                request.cost,
            "date":
                request.date,
            "user_id":
                user_id
        }

        response = (
            OtherCostRecordRepository
            .create(body)
        )

        return response.json()