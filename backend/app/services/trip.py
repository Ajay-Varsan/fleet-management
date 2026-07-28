from sqlalchemy.orm import Session
from app.repositories.trip import TripRepository
from app.repositories.vehicle import VehicleRepository
from app.repositories.driver import DriverRepository
from app.repositories.fleet import FleetRepository
from app.models.trip import Trip, TripStatus
from app.models.vehicle import VehicleStatus
from app.models.driver import DriverStatus
from app.schemas.trip import TripCreate, TripUpdate
from app.core.exceptions import NotFoundException, BusinessRuleException

class TripService:
    def __init__(self, db: Session):
        self.repo = TripRepository(db)
        self.vehicle_repo = VehicleRepository(db)
        self.driver_repo = DriverRepository(db)
        self.fleet_repo = FleetRepository(db)

    def create(self, data: TripCreate) -> Trip:
        vehicle = self.vehicle_repo.get(data.vehicle_id)
        if not vehicle:
            raise NotFoundException("Vehicle not found")
        driver = self.driver_repo.get(data.driver_id)
        if not driver:
            raise NotFoundException("Driver not found")
        if not self.fleet_repo.get(data.fleet_id):
            raise NotFoundException("Fleet not found")
        if vehicle.fleet_id != data.fleet_id:
            raise BusinessRuleException("Vehicle does not belong to the selected fleet")
        trip = Trip(**data.model_dump())
        return self.repo.create(trip)

    def get(self, trip_id: str) -> Trip:
        trip = self.repo.get(trip_id)
        if not trip:
            raise NotFoundException("Trip not found")
        return trip

    def list(self, skip=0, limit=100):
        return self.repo.list(skip, limit)

    def update(self, trip_id: str, data: TripUpdate) -> Trip:
        trip = self.get(trip_id)
        payload = data.model_dump(exclude_unset=True)
        new_status = payload.get("status")

        if new_status == TripStatus.ONGOING and trip.status != TripStatus.ONGOING:
            if self.repo.get_ongoing_by_driver(trip.driver_id):
                raise BusinessRuleException("Driver already has an ongoing trip")
            if self.repo.get_ongoing_by_vehicle(trip.vehicle_id):
                raise BusinessRuleException("Vehicle already has an ongoing trip")
            self._set_vehicle_status(trip.vehicle_id, VehicleStatus.IN_TRIP)
            self._set_driver_status(trip.driver_id, DriverStatus.ON_TRIP)

        elif new_status in (TripStatus.COMPLETED, TripStatus.CANCELLED) and trip.status == TripStatus.ONGOING:
            self._set_vehicle_status(trip.vehicle_id, VehicleStatus.AVAILABLE)
            self._set_driver_status(trip.driver_id, DriverStatus.AVAILABLE)

        for k, v in payload.items():
            setattr(trip, k, v)
        return self.repo.update(trip)

    def delete(self, trip_id: str) -> None:
        trip = self.get(trip_id)
        if trip.status == TripStatus.ONGOING:
            raise BusinessRuleException("Cannot delete an ongoing trip")
        self.repo.delete(trip)

    def search_by_status(self, status: TripStatus):
        return self.repo.search_by_status(status)

    def _set_vehicle_status(self, vehicle_id: str, status: VehicleStatus):
        vehicle = self.vehicle_repo.get(vehicle_id)
        vehicle.status = status
        self.vehicle_repo.update(vehicle)

    def _set_driver_status(self, driver_id: str, status: DriverStatus):
        driver = self.driver_repo.get(driver_id)
        driver.status = status
        self.driver_repo.update(driver)
