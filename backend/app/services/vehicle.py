from sqlalchemy.orm import Session
from app.repositories.vehicle import VehicleRepository
from app.repositories.fleet import FleetRepository
from app.models.vehicle import Vehicle, VehicleStatus
from app.schemas.vehicle import VehicleCreate, VehicleUpdate
from app.core.exceptions import NotFoundException, ConflictException, BusinessRuleException

class VehicleService:
    def __init__(self, db: Session):
        self.repo = VehicleRepository(db)
        self.fleet_repo = FleetRepository(db)

    def create(self, data: VehicleCreate) -> Vehicle:
        if not self.fleet_repo.get(data.fleet_id):
            raise NotFoundException("Fleet not found")
        if self.repo.get_by_registration(data.registration_number):
            raise ConflictException("Registration number already exists")
        vehicle = Vehicle(**data.model_dump())
        return self.repo.create(vehicle)

    def get(self, vehicle_id: str) -> Vehicle:
        vehicle = self.repo.get(vehicle_id)
        if not vehicle:
            raise NotFoundException("Vehicle not found")
        return vehicle

    def list(self, skip=0, limit=100):
        return self.repo.list(skip, limit)

    def update(self, vehicle_id: str, data: VehicleUpdate) -> Vehicle:
        vehicle = self.get(vehicle_id)
        payload = data.model_dump(exclude_unset=True)
        if "registration_number" in payload:
            existing = self.repo.get_by_registration(payload["registration_number"])
            if existing and existing.id != vehicle_id:
                raise ConflictException("Registration number already exists")
        if "fleet_id" in payload and not self.fleet_repo.get(payload["fleet_id"]):
            raise NotFoundException("Fleet not found")
        for k, v in payload.items():
            setattr(vehicle, k, v)
        return self.repo.update(vehicle)

    def delete(self, vehicle_id: str) -> None:
        vehicle = self.get(vehicle_id)
        if vehicle.status == VehicleStatus.IN_TRIP:
            raise BusinessRuleException("Cannot delete a vehicle currently in trip")
        self.repo.delete(vehicle)

    def search(self, registration_number: str):
        return self.repo.search_by_registration(registration_number)
