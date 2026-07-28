from typing import Optional
from pydantic import BaseModel, ConfigDict

class FleetBase(BaseModel):
    name: str
    location: str
    description: Optional[str] = None

class FleetCreate(FleetBase):
    pass

class FleetUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None

class FleetOut(FleetBase):
    model_config = ConfigDict(from_attributes=True)
    id: str

class FleetOutWithCounts(FleetOut):
    vehicle_count: int = 0
