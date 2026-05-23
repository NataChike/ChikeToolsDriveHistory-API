import requests

from fastapi import HTTPException

from config.settings import (
    SUPABASE_URL,
    SUPABASE_SERVICE_ROLE_KEY
)

class UserProfileService:

    @staticmethod
    def get_username(
        user_id: str
    ) -> str:

        url = (
            f"{SUPABASE_URL}"
            f"/rest/v1/user_profiles"
            f"?id=eq.{user_id}"
            f"&select=username"
        )

        headers = {

            "apikey":
                SUPABASE_SERVICE_ROLE_KEY,

            "Authorization":
                f"Bearer "
                f"{SUPABASE_SERVICE_ROLE_KEY}"
        }

        response = requests.get(
            url,
            headers=headers
        )

        if response.status_code != 200:

            raise HTTPException(
                status_code=500,
                detail="Supabase error"
            )

        data = response.json()

        if not data:

            raise HTTPException(
                status_code=404,
                detail="Profile not found"
            )

        return data[0]["username"]