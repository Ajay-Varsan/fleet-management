import enum
import uuid
from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class RoleEnum(str, enum.Enum):
    ADMIN = "Admin"
    FLEET_MANAGER = "Fleet Manager"

class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[RoleEnum] = mapped_column(Enum(RoleEnum), default=RoleEnum.FLEET_MANAGER, nullable=False)
