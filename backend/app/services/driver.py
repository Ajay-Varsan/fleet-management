from sqlalchemy.orm import Session
from app.repositories.driver import DriverRepository
from app.models.driver import Driver, DriverStatus
from app.schemas.driver import DriverCreate, DriverUpdate
from app.core.exceptions import NotFoundException, ConflictException, BusinessRuleException

class DriverService:
    def __init__(self, db: Session):
        self.repo = DriverRepository(db)

    def create(self, data: DriverCreate) -> Driver:
        if self.repo.get_by_license(data.license_number):
            raise ConflictException("License number already exists")
        driver = Driver(**data.model_dump())
        return self.repo.create(driver)

    def get(self, driver_id: str) -> Driver:
        driver = self.repo.get(driver_id)
        if not driver:
            raise NotFoundException("Driver not found")
        return driver

    def list(self, skip=0, limit=100):
        return self.repo.list(skip, limit)

    def update(self, driver_id: str, data: DriverUpdate) -> Driver:
        driver = self.get(driver_id)
        payload = data.model_dump(exclude_unset=True)
        if "license_number" in payload:
            existing = self.repo.get_by_license(payload["license_number"])
            if existing and existing.id != driver_id:
                raise ConflictException("License number already exists")
        for k, v in payload.items():
            setattr(driver, k, v)
        return self.repo.update(driver)

    def delete(self, driver_id: str) -> None:
        driver = self.get(driver_id)
        if driver.status == DriverStatus.ON_TRIP:
            raise BusinessRuleException("Cannot delete a driver currently on trip")
        self.repo.delete(driver)

    def search(self, name: str):
        return self.repo.search_by_name(name)
