from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.common import ResponseModel
from app.services.vehicle import VehicleService
from app.services.driver import DriverService
from app.services.fleet import FleetService
from app.services.trip import TripService
from app.models.trip import TripStatus
from app.schemas.vehicle import VehicleOut
from app.schemas.driver import DriverOut
from app.schemas.fleet import FleetOut
from app.schemas.trip import TripOut

router = APIRouter(prefix="/search", tags=["Search"], dependencies=[Depends(get_current_user)])

@router.get("/vehicles", response_model=ResponseModel)
def search_vehicles(q: str = Query(...), db: Session = Depends(get_db)):
    results = VehicleService(db).search(q)
    return ResponseModel(data=[VehicleOut.model_validate(r) for r in results])

@router.get("/drivers", response_model=ResponseModel)
def search_drivers(q: str = Query(...), db: Session = Depends(get_db)):
    results = DriverService(db).search(q)
    return ResponseModel(data=[DriverOut.model_validate(r) for r in results])

@router.get("/fleets", response_model=ResponseModel)
def search_fleets(q: str = Query(...), db: Session = Depends(get_db)):
    results = FleetService(db).search(q)
    return ResponseModel(data=[FleetOut.model_validate(r) for r in results])

@router.get("/trips", response_model=ResponseModel)
def search_trips(status: TripStatus = Query(...), db: Session = Depends(get_db)):
    results = TripService(db).search_by_status(status)
    return ResponseModel(data=[TripOut.model_validate(r) for r in results])
