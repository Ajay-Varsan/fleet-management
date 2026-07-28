from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import get_current_user
from app.schemas.driver import DriverCreate, DriverUpdate, DriverOut
from app.schemas.common import ResponseModel
from app.services.driver import DriverService

router = APIRouter(prefix="/drivers", tags=["Drivers"], dependencies=[Depends(get_current_user)])

@router.post("", response_model=ResponseModel[DriverOut], status_code=201)
def create_driver(data: DriverCreate, db: Session = Depends(get_db)):
    driver = DriverService(db).create(data)
    return ResponseModel(message="Driver created", data=DriverOut.model_validate(driver))

@router.get("", response_model=ResponseModel[List[DriverOut]])
def list_drivers(name: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    svc = DriverService(db)
    drivers = svc.search(name) if name else svc.list(skip, limit)
    return ResponseModel(data=[DriverOut.model_validate(d) for d in drivers])

@router.get("/{driver_id}", response_model=ResponseModel[DriverOut])
def get_driver(driver_id: str, db: Session = Depends(get_db)):
    driver = DriverService(db).get(driver_id)
    return ResponseModel(data=DriverOut.model_validate(driver))

@router.put("/{driver_id}", response_model=ResponseModel[DriverOut])
def update_driver(driver_id: str, data: DriverUpdate, db: Session = Depends(get_db)):
    driver = DriverService(db).update(driver_id, data)
    return ResponseModel(message="Driver updated", data=DriverOut.model_validate(driver))

@router.delete("/{driver_id}", response_model=ResponseModel[None])
def delete_driver(driver_id: str, db: Session = Depends(get_db)):
    DriverService(db).delete(driver_id)
    return ResponseModel(message="Driver deleted")
