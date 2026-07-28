from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field
from app.models.trip import TripStatus

class TripBase(BaseModel):
    fleet_id: str
    vehicle_id: str
    driver_id: str
    source: str
    destination: str
    start_date: datetime
    end_date: Optional[datetime] = None
    distance: float = Field(gt=0)

class TripCreate(TripBase):
    pass

class TripUpdate(BaseModel):
    source: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    distance: Optional[float] = None
    status: Optional[TripStatus] = None

class TripOut(TripBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    status: TripStatus
