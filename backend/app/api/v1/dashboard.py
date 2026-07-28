from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.dashboard import DashboardStats
from app.schemas.common import ResponseModel
from app.services.dashboard import DashboardService

router = APIRouter(prefix="/dashboard", tags=["Dashboard"], dependencies=[Depends(get_current_user)])

@router.get("/stats", response_model=ResponseModel[DashboardStats])
def get_stats(db: Session = Depends(get_db)):
    return ResponseModel(data=DashboardService(db).get_stats())
