from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle
from app.repositories.base import BaseRepository

class VehicleRepository(BaseRepository[Vehicle]):
    def __init__(self, db: Session):
        super().__init__(Vehicle, db)

    def get_by_registration(self, registration_number: str):
        return self.db.query(Vehicle).filter(Vehicle.registration_number == registration_number).first()

    def search_by_registration(self, query: str):
        return self.db.query(Vehicle).filter(Vehicle.registration_number.ilike(f"%{query}%")).all()

    def count_available(self) -> int:
        from app.models.vehicle import VehicleStatus
        return self.db.query(Vehicle).filter(Vehicle.status == VehicleStatus.AVAILABLE).count()
