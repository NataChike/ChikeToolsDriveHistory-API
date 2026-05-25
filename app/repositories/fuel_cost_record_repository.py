import requests

from app.config.settings import SUPABASE_SERVICE_ROLE_KEY, SUPABASE_URL




class FuelCostRecordRepository:

    @staticmethod
    def create(
        body: dict
    ):
        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/fuel_cost_records"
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
        response = requests.post(
            url,
            headers=headers,
            json=body
        )
        print(body, flush=True)
        print(response.status_code, flush=True)
        print(response.text, flush=True)

        return response

    @staticmethod
    def find_by_user_id(
        from_: str,
        to: str,
        user_id: str
    ):

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/fuel_cost_records"
            f"?user_id=eq.{user_id}"
            f"&date=gte.{from_}"
            f"&date=lte.{to}"
            f"&order=date.asc"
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