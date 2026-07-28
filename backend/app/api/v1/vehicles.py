from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.vehicle import VehicleCreate, VehicleUpdate, VehicleOut
from app.schemas.common import ResponseModel
from app.services.vehicle import VehicleService

router = APIRouter(prefix="/vehicles", tags=["Vehicles"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ResponseModel[VehicleOut], status_code=201)
def create_vehicle(data: VehicleCreate, db: Session = Depends(get_db)):
    vehicle = VehicleService(db).create(data)
    return ResponseModel(message="Vehicle created", data=VehicleOut.model_validate(vehicle))

@router.get("", response_model=ResponseModel[List[VehicleOut]])
def list_vehicles(registration_number: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    svc = VehicleService(db)
    vehicles = svc.search(registration_number) if registration_number else svc.list(skip, limit)
    return ResponseModel(data=[VehicleOut.model_validate(v) for v in vehicles])

@router.get("/{vehicle_id}", response_model=ResponseModel[VehicleOut])
def get_vehicle(vehicle_id: str, db: Session = Depends(get_db)):
    vehicle = VehicleService(db).get(vehicle_id)
    return ResponseModel(data=VehicleOut.model_validate(vehicle))

@router.put("/{vehicle_id}", response_model=ResponseModel[VehicleOut])
def update_vehicle(vehicle_id: str, data: VehicleUpdate, db: Session = Depends(get_db)):
    vehicle = VehicleService(db).update(vehicle_id, data)
    return ResponseModel(message="Vehicle updated", data=VehicleOut.model_validate(vehicle))

@router.delete("/{vehicle_id}", response_model=ResponseModel[None])
def delete_vehicle(vehicle_id: str, db: Session = Depends(get_db)):
    VehicleService(db).delete(vehicle_id)
    return ResponseModel(message="Vehicle deleted")
