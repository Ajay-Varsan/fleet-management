"""initial schema

Revision ID: 0001
Revises:
Create Date: 2026-07-26

"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("full_name", sa.String(255), nullable=False),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("role", sa.Enum("ADMIN", "FLEET_MANAGER", name="roleenum"), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"])

    op.create_table(
        "fleets",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("location", sa.String(255), nullable=False),
        sa.Column("description", sa.String(1000), nullable=True),
    )
    op.create_index("ix_fleets_name", "fleets", ["name"])

    op.create_table(
        "vehicles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("registration_number", sa.String(50), nullable=False, unique=True),
        sa.Column("manufacturer", sa.String(100), nullable=False),
        sa.Column("model", sa.String(100), nullable=False),
        sa.Column("year", sa.Integer, nullable=False),
        sa.Column("fuel_type", sa.Enum("PETROL", "DIESEL", "ELECTRIC", "CNG", "HYBRID", name="fueltype"), nullable=False),
        sa.Column("capacity", sa.Integer, nullable=False),
        sa.Column("status", sa.Enum("AVAILABLE", "IN_TRIP", "MAINTENANCE", name="vehiclestatus"), nullable=False),
        sa.Column("fleet_id", sa.String(36), sa.ForeignKey("fleets.id"), nullable=False),
    )
    op.create_index("ix_vehicles_registration_number", "vehicles", ["registration_number"])
    op.create_index("ix_vehicles_status", "vehicles", ["status"])
    op.create_index("ix_vehicles_fleet_id", "vehicles", ["fleet_id"])

    op.create_table(
        "drivers",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("phone", sa.String(20), nullable=False),
        sa.Column("license_number", sa.String(50), nullable=False, unique=True),
        sa.Column("years_of_experience", sa.Integer, nullable=False),
        sa.Column("status", sa.Enum("AVAILABLE", "ON_TRIP", "OFF_DUTY", name="driverstatus"), nullable=False),
    )
    op.create_index("ix_drivers_name", "drivers", ["name"])
    op.create_index("ix_drivers_license_number", "drivers", ["license_number"])
    op.create_index("ix_drivers_status", "drivers", ["status"])

    op.create_table(
        "trips",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("fleet_id", sa.String(36), sa.ForeignKey("fleets.id"), nullable=False),
        sa.Column("vehicle_id", sa.String(36), sa.ForeignKey("vehicles.id"), nullable=False),
        sa.Column("driver_id", sa.String(36), sa.ForeignKey("drivers.id"), nullable=False),
        sa.Column("source", sa.String(255), nullable=False),
        sa.Column("destination", sa.String(255), nullable=False),
        sa.Column("start_date", sa.DateTime, nullable=False),
        sa.Column("end_date", sa.DateTime, nullable=True),
        sa.Column("distance", sa.Float, nullable=False),
        sa.Column("status", sa.Enum("SCHEDULED", "ONGOING", "COMPLETED", "CANCELLED", name="tripstatus"), nullable=False),
    )
    op.create_index("ix_trips_fleet_id", "trips", ["fleet_id"])
    op.create_index("ix_trips_vehicle_id", "trips", ["vehicle_id"])
    op.create_index("ix_trips_driver_id", "trips", ["driver_id"])
    op.create_index("ix_trips_status", "trips", ["status"])


def downgrade():
    op.drop_table("trips")
    op.drop_table("drivers")
    op.drop_table("vehicles")
    op.drop_table("fleets")
    op.drop_table("users")
    op.execute("DROP TYPE IF EXISTS roleenum")
    op.execute("DROP TYPE IF EXISTS fueltype")
    op.execute("DROP TYPE IF EXISTS vehiclestatus")
    op.execute("DROP TYPE IF EXISTS driverstatus")
    op.execute("DROP TYPE IF EXISTS tripstatus")
