import requests

from config.settings import (
    SUPABASE_URL,
    SUPABASE_SERVICE_ROLE_KEY
)

class PlaceRecordRepository:

    @staticmethod
    def create(
        body: dict
    ):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/place_records"
        )
        headers = {
            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}",
            "Content-Type":
                "application/json",
            "Prefer":
                "return=representation"
        }
        return requests.post(
            url,
            headers=headers,
            json=body
        )

    @staticmethod
    def find_by_user_id(
        from_: str,
        to: str,
        user_id: str
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/place_records"
            f"?user_id=eq.{user_id}"
            f"&place_date=gte.{from_}"
            f"&place_date=lte.{to}"
            f"&order=place_date.asc"
        )

        headers = {
            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}"
        }

        return requests.get(
            url,
            headers=headers
        )

    @staticmethod
    def find_by_user_id_and_by_prefectre(
        from_: str,
        to: str,
        prefecture: str,
        user_id: str
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/place_records"
            f"?user_id=eq.{user_id}"
            f"?prefecture=eq.{prefecture}"
            f"&place_date=gte.{from_}"
            f"&place_date=lte.{to}"
            f"&order=place_date.asc"
        )

        headers = {
            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,
            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}"
        }

        return requests.get(
            url,
            headers=headers
        )