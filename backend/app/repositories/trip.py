from sqlalchemy.orm import Session
from app.models.trip import Trip, TripStatus
from app.repositories.base import BaseRepository

class TripRepository(BaseRepository[Trip]):
    def __init__(self, db: Session):
        super().__init__(Trip, db)

    def get_ongoing_by_driver(self, driver_id: str):
        return self.db.query(Trip).filter(Trip.driver_id == driver_id, Trip.status == TripStatus.ONGOING).first()

    def get_ongoing_by_vehicle(self, vehicle_id: str):
        return self.db.query(Trip).filter(Trip.vehicle_id == vehicle_id, Trip.status == TripStatus.ONGOING).first()

    def search_by_status(self, status: TripStatus):
        return self.db.query(Trip).filter(Trip.status == status).all()

    def by_vehicle_grouped(self):
        from sqlalchemy import func
        return self.db.query(Trip.vehicle_id, func.count(Trip.id)).group_by(Trip.vehicle_id).all()

    def by_driver_grouped(self):
        from sqlalchemy import func
        return self.db.query(Trip.driver_id, func.count(Trip.id)).group_by(Trip.driver_id).all()

    def count_by_status(self, status: TripStatus) -> int:
        return self.db.query(Trip).filter(Trip.status == status).count()
