from sqlalchemy.orm import Session
from app.models.trip import TripStatus
from app.repositories.fleet import FleetRepository
from app.repositories.vehicle import VehicleRepository
from app.repositories.driver import DriverRepository
from app.repositories.trip import TripRepository
from app.schemas.dashboard import DashboardStats

class DashboardService:
    def __init__(self, db: Session):
        self.fleet_repo = FleetRepository(db)
        self.vehicle_repo = VehicleRepository(db)
        self.driver_repo = DriverRepository(db)
        self.trip_repo = TripRepository(db)

    def get_stats(self) -> DashboardStats:
        return DashboardStats(
            total_fleets=self.fleet_repo.db.query(self.fleet_repo.model).count(),
            total_vehicles=self.vehicle_repo.db.query(self.vehicle_repo.model).count(),
            total_drivers=self.driver_repo.db.query(self.driver_repo.model).count(),
            available_vehicles=self.vehicle_repo.count_available(),
            ongoing_trips=self.trip_repo.count_by_status(TripStatus.ONGOING),
            completed_trips=self.trip_repo.count_by_status(TripStatus.COMPLETED),
        )
