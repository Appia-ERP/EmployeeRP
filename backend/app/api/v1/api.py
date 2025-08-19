from fastapi import APIRouter
from app.api.v1.endpoints import companies, users, managers, attendance, performance, rewards, documents, leave, auth

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(companies.router, prefix="/companies", tags=["companies"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(managers.router, prefix="/managers", tags=["managers"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["attendance"])
api_router.include_router(performance.router, prefix="/performance", tags=["performance"])
api_router.include_router(rewards.router, prefix="/rewards", tags=["rewards"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(leave.router, prefix="/leave", tags=["leave"])
