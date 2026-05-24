import uuid

from app.models.place_record.create_place_record_request import CreatePlaceRecordRequest, CreatePlaceRecordRequest
from app.models.place_record.place_record_response import PlaceRecordResponse
from app.repositories.place_record_repository import PlaceRecordRepository
import logging

logger = logging.getLogger(__name__)

class PlaceRecordService:

    @staticmethod
    def find_place_record(
        from_: str,
        to: str,
        user_id: str
    ):

        response = (
            PlaceRecordRepository
            .find_by_user_id(from_, to, user_id)
        )
        json_data = response.json()
        logger.info(json_data)
        json_data = response.json()
        records = json_data["data"]
        return [
            PlaceRecordResponse.model_validate(record)
            for record in records
        ]

    @staticmethod
    def find_place_record_by_prefecture(
            from_,
            to,
            prefecture,
            user_id
        ):

        response = (
            PlaceRecordRepository
            .find_by_user_id_and_by_prefectre(from_, to, prefecture, user_id)
        )

        return response.json()

    @staticmethod
    def create_place_record(
        request: CreatePlaceRecordRequest,
        user_id: str
    ):
        
        body = {
            "id":
                str(uuid.uuid4()),
            "placename":
                request.placename,
            "address":
                request.address,
            "prefecture":
                request.prefecture,
            "latitude":
                request.latitude,
            "longitude":
                request.longitude,
            "date":
                request.date,
            "user_id":
                user_id
        }

        response = (
            PlaceRecordRepository
            .create(body)
        )

        return response.json()