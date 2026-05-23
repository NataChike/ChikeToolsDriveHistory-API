from fastapi import FastAPI
from app.routes import user_profile

# プロジェクト名
app = FastAPI(title="ChikeToolsDriveRecordAPI")

# ルーターを登録
app.include_router(user_profile)