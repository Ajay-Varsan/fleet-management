from sqlalchemy.orm import Session
from app.repositories.fleet import FleetRepository
from app.repositories.vehicle import VehicleRepository
from app.models.fleet import Fleet
from app.schemas.fleet import FleetCreate, FleetUpdate
from app.core.exceptions import NotFoundException, BusinessRuleException

class FleetService:
    def __init__(self, db: Session):
        self.repo = FleetRepository(db)
        self.vehicle_repo = VehicleRepository(db)

    def create(self, data: FleetCreate) -> Fleet:
        fleet = Fleet(**data.model_dump())
        return self.repo.create(fleet)

    def get(self, fleet_id: str) -> Fleet:
        fleet = self.repo.get(fleet_id)
        if not fleet:
            raise NotFoundException("Fleet not found")
        return fleet

    def list(self, skip=0, limit=100):
        return self.repo.list(skip, limit)

    def update(self, fleet_id: str, data: FleetUpdate) -> Fleet:
        fleet = self.get(fleet_id)
        for k, v in data.model_dump(exclude_unset=True).items():
            setattr(fleet, k, v)
        return self.repo.update(fleet)

    def delete(self, fleet_id: str) -> None:
        fleet = self.get(fleet_id)
        if fleet.vehicles:
            raise BusinessRuleException("Cannot delete fleet with assigned vehicles")
        self.repo.delete(fleet)

    def search(self, name: str):
        return self.repo.search_by_name(name)
