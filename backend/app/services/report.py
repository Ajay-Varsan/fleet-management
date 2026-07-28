from sqlalchemy.orm import Session
from app.repositories.trip import TripRepository
from app.repositories.fleet import FleetRepository
from app.repositories.vehicle import VehicleRepository

class ReportService:
    def __init__(self, db: Session):
        self.trip_repo = TripRepository(db)
        self.fleet_repo = FleetRepository(db)
        self.vehicle_repo = VehicleRepository(db)

    def trips_by_vehicle(self):
        rows = self.trip_repo.by_vehicle_grouped()
        return [{"vehicle_id": vid, "trip_count": count} for vid, count in rows]

    def trips_by_driver(self):
        rows = self.trip_repo.by_driver_grouped()
        return [{"driver_id": did, "trip_count": count} for did, count in rows]

    def fleet_summary(self):
        fleets = self.fleet_repo.list(limit=1000)
        summary = []
        for fleet in fleets:
            summary.append({
                "fleet_id": fleet.id,
                "fleet_name": fleet.name,
                "vehicle_count": len(fleet.vehicles),
            })
        return summary
