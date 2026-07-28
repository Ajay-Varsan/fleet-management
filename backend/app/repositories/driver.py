from sqlalchemy.orm import Session
from app.models.driver import Driver
from app.repositories.base import BaseRepository

class DriverRepository(BaseRepository[Driver]):
    def __init__(self, db: Session):
        super().__init__(Driver, db)

    def get_by_license(self, license_number: str):
        return self.db.query(Driver).filter(Driver.license_number == license_number).first()

    def search_by_name(self, name: str):
        return self.db.query(Driver).filter(Driver.name.ilike(f"%{name}%")).all()
