from sqlalchemy.orm import Session
from app.models.fleet import Fleet
from app.repositories.base import BaseRepository

class FleetRepository(BaseRepository[Fleet]):
    def __init__(self, db: Session):
        super().__init__(Fleet, db)

    def search_by_name(self, name: str):
        return self.db.query(Fleet).filter(Fleet.name.ilike(f"%{name}%")).all()
