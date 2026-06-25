from app.models.place_record.create_place_record_request import CreatePlaceRecordRequest, CreatePlaceRecordRequest
from app.models.place_record.place_record_response import PlaceRecordResponse
from app.repositories.place_record_repository import PlaceRecordRepository
import logging

from app.utils.date_util import get_next_month

logger = logging.getLogger(__name__)

class PlaceRecordService:

    @staticmethod
    def find_place_record(
        from_: str,
        to: str,
        user_id: str
    ):
        to = get_next_month(to)
        response = (
            PlaceRecordRepository
            .find_by_user_id(from_, to, user_id)
        )

        json_data = response.json()

        return [
            PlaceRecordResponse.model_validate(record)
            for record in json_data
        ]

    @staticmethod
    def find_place_record_by_prefecture(
            from_,
            to,
            prefecture,
            user_id
        ):
        to = get_next_month(to)
        response = (
            PlaceRecordRepository
            .find_by_user_id_and_by_prefecture(from_, to, prefecture, user_id)
        )

        return response.json()

    @staticmethod
    def create_place_record(
        request: CreatePlaceRecordRequest,
        user_id: str
    ):
        
        body = {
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