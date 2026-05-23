from pydantic import BaseModel

class UserProfileRequest(BaseModel):
    access_token: str