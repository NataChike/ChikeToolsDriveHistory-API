from app.models.other_cost_record.create_other_cost_record_request import CreateOtherCostRecordRequest
from app.repositories.other_cost_record_repository import OtherCostRecordRepository
from app.utils.date_util import get_next_month



class OtherCostRecordService:

    @staticmethod
    def find_other_cost_record(
        from_: str,
        to: str,
        user_id: str
    ):
        to = get_next_month(to)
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