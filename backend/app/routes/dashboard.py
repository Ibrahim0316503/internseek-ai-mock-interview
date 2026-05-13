from fastapi import APIRouter, Depends
from app.models.dashboard import DashboardData
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

def get_dashboard_service():
    from main import dashboard_service
    return dashboard_service

@router.get("/{user_id}", response_model=DashboardData)
async def get_dashboard(
    user_id: str,
    service: DashboardService = Depends(get_dashboard_service)
):
    """
    Get comprehensive dashboard data for a user
    """
    return service.get_dashboard_data(user_id)
