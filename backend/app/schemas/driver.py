from typing import Optional
from pydantic import BaseModel, ConfigDict, Field
from app.models.driver import DriverStatus

class DriverBase(BaseModel):
    name: str
    phone: str
    license_number: str
    years_of_experience: int = Field(ge=0)

class DriverCreate(DriverBase):
    pass

class DriverUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    license_number: Optional[str] = None
    years_of_experience: Optional[int] = None
    status: Optional[DriverStatus] = None

class DriverOut(DriverBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    status: DriverStatus
