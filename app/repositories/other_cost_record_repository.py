import requests

from config.settings import (
    SUPABASE_URL,
    SUPABASE_SERVICE_ROLE_KEY
)


class OtherCostRecordRepository:

    @staticmethod
    def create(
        body: dict
    ):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/other_cost_records"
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
            f"/rest/v1/other_cost_records"
            f"?user_id=eq.{user_id}"
            f"&movement_date=gte.{from_}"
            f"&movement_date=lte.{to}"
            f"&order=movement_date.asc"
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