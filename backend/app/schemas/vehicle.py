from typing import Optional
from pydantic import BaseModel, ConfigDict, Field
from app.models.vehicle import VehicleStatus, FuelType

class VehicleBase(BaseModel):
    registration_number: str
    manufacturer: str
    model: str
    year: int = Field(ge=1980, le=2100)
    fuel_type: FuelType
    capacity: int = Field(gt=0)
    fleet_id: str

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(BaseModel):
    registration_number: Optional[str] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    fuel_type: Optional[FuelType] = None
    capacity: Optional[int] = None
    status: Optional[VehicleStatus] = None
    fleet_id: Optional[str] = None

class VehicleOut(VehicleBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    status: VehicleStatus
