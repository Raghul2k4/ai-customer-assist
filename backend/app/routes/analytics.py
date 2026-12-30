from fastapi import APIRouter
from app.services import analytics_service

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/overview")
def get_overview():
    return analytics_service.get_analytics_overview()


@router.get("/priorities")
def get_priorities():
    return analytics_service.get_priorities()
