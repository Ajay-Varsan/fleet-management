from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.common import ResponseModel
from app.services.report import ReportService

router = APIRouter(prefix="/reports", tags=["Reports"], dependencies=[Depends(get_current_user)])

@router.get("/trips-by-vehicle", response_model=ResponseModel)
def trips_by_vehicle(db: Session = Depends(get_db)):
    return ResponseModel(data=ReportService(db).trips_by_vehicle())

@router.get("/trips-by-driver", response_model=ResponseModel)
def trips_by_driver(db: Session = Depends(get_db)):
    return ResponseModel(data=ReportService(db).trips_by_driver())

@router.get("/fleet-summary", response_model=ResponseModel)
def fleet_summary(db: Session = Depends(get_db)):
    return ResponseModel(data=ReportService(db).fleet_summary())
