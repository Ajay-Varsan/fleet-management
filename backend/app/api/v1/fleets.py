from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.fleet import FleetCreate, FleetUpdate, FleetOut
from app.schemas.common import ResponseModel
from app.services.fleet import FleetService

router = APIRouter(prefix="/fleets", tags=["Fleets"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ResponseModel[FleetOut], status_code=201)
def create_fleet(data: FleetCreate, db: Session = Depends(get_db)):
    fleet = FleetService(db).create(data)
    return ResponseModel(message="Fleet created", data=FleetOut.model_validate(fleet))

@router.get("", response_model=ResponseModel[List[FleetOut]])
def list_fleets(name: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    svc = FleetService(db)
    fleets = svc.search(name) if name else svc.list(skip, limit)
    return ResponseModel(data=[FleetOut.model_validate(f) for f in fleets])

@router.get("/{fleet_id}", response_model=ResponseModel[FleetOut])
def get_fleet(fleet_id: str, db: Session = Depends(get_db)):
    fleet = FleetService(db).get(fleet_id)
    return ResponseModel(data=FleetOut.model_validate(fleet))

@router.put("/{fleet_id}", response_model=ResponseModel[FleetOut])
def update_fleet(fleet_id: str, data: FleetUpdate, db: Session = Depends(get_db)):
    fleet = FleetService(db).update(fleet_id, data)
    return ResponseModel(message="Fleet updated", data=FleetOut.model_validate(fleet))

@router.delete("/{fleet_id}", response_model=ResponseModel[None])
def delete_fleet(fleet_id: str, db: Session = Depends(get_db)):
    FleetService(db).delete(fleet_id)
    return ResponseModel(message="Fleet deleted")
