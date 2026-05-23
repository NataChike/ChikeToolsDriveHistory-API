from fastapi import FastAPI
from app.routes.user_profile import router as user_profile_router
from app.routes.fuel_cost_record import router as fuel_cost_record_router
from app.routes.movement_record import router as movement_record_router
from app.routes.oil_cost_record import router as oil_cost_record_router
from app.routes.other_cost_record import router as other_cost_record_router
from app.routes.place_record import router as place_record_router

# プロジェクト名
app = FastAPI(title="ChikeToolsDriveRecordAPI")

# ルーターを登録
app.include_router(user_profile_router)
app.include_router(fuel_cost_record_router)
app.include_router(movement_record_router)
app.include_router(oil_cost_record_router)
app.include_router(other_cost_record_router)
app.include_router(place_record_router)