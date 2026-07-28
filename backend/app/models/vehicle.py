import enum
import uuid
from sqlalchemy import String, Integer, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class VehicleStatus(str, enum.Enum):
    AVAILABLE = "Available"
    IN_TRIP = "In Trip"
    MAINTENANCE = "Maintenance"

class FuelType(str, enum.Enum):
    PETROL = "Petrol"
    DIESEL = "Diesel"
    ELECTRIC = "Electric"
    CNG = "CNG"
    HYBRID = "Hybrid"

class Vehicle(Base):
    __tablename__ = "vehicles"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    registration_number: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    manufacturer: Mapped[str] = mapped_column(String(100), nullable=False)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    fuel_type: Mapped[FuelType] = mapped_column(Enum(FuelType), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[VehicleStatus] = mapped_column(Enum(VehicleStatus), default=VehicleStatus.AVAILABLE, index=True)
    fleet_id: Mapped[str] = mapped_column(String(36), ForeignKey("fleets.id"), index=True, nullable=False)

    fleet = relationship("Fleet", back_populates="vehicles")
    trips = relationship("Trip", back_populates="vehicle")
