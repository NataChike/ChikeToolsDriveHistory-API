import uuid

from app.models.movement_record.create_movement_record_request import CreateMovementRecordRequest
from app.repositories.movement_record_repository import (
    MovementRecordRepository
)

class MovementRecordService:

    @staticmethod
    def find_movement_record(
        from_: str,
        to: str,
        user_id: str
    ):

        response = (
            MovementRecordRepository
            .find_by_user_id(from_, to, user_id)
        )

        return response.json()

    @staticmethod
    def create_movement_record(
        request: CreateMovementRecordRequest,
        user_id: str
    ):
        
        body = {
            "id":
                str(uuid.uuid4()),
            "mileage":
                request.mileage,
            "afe":
                request.afe,
            "year_month":
                request.year_month,
            "user_id":
                user_id
        }

        response = (
            MovementRecordRepository
            .create(body)
        )

        return response.json()