from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.trip import TripCreate, TripUpdate, TripOut
from app.schemas.common import ResponseModel
from app.services.trip import TripService
from app.models.trip import TripStatus

router = APIRouter(prefix="/trips", tags=["Trips"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ResponseModel[TripOut], status_code=201)
def create_trip(data: TripCreate, db: Session = Depends(get_db)):
    trip = TripService(db).create(data)
    return ResponseModel(message="Trip created", data=TripOut.model_validate(trip))

@router.get("", response_model=ResponseModel[List[TripOut]])
def list_trips(status: Optional[TripStatus] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    svc = TripService(db)
    trips = svc.search_by_status(status) if status else svc.list(skip, limit)
    return ResponseModel(data=[TripOut.model_validate(t) for t in trips])

@router.get("/{trip_id}", response_model=ResponseModel[TripOut])
def get_trip(trip_id: str, db: Session = Depends(get_db)):
    trip = TripService(db).get(trip_id)
    return ResponseModel(data=TripOut.model_validate(trip))

@router.put("/{trip_id}", response_model=ResponseModel[TripOut])
def update_trip(trip_id: str, data: TripUpdate, db: Session = Depends(get_db)):
    trip = TripService(db).update(trip_id, data)
    return ResponseModel(message="Trip updated", data=TripOut.model_validate(trip))

@router.delete("/{trip_id}", response_model=ResponseModel[None])
def delete_trip(trip_id: str, db: Session = Depends(get_db)):
    TripService(db).delete(trip_id)
    return ResponseModel(message="Trip deleted")
