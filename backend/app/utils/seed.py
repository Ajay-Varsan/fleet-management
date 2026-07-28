"""Run with: python -m app.utils.seed"""
from datetime import datetime, timedelta
from app.database.session import SessionLocal
from app.core.security import hash_password
from app.models.user import User, RoleEnum
from app.models.fleet import Fleet
from app.models.vehicle import Vehicle, VehicleStatus, FuelType
from app.models.driver import Driver, DriverStatus
from app.models.trip import Trip, TripStatus

def seed():
    db = SessionLocal()
    try:
        if db.query(User).first():
            print("Database already seeded. Skipping.")
            return

        admin = User(email="admin@fleettrack.com", full_name="Admin User",
                     hashed_password=hash_password("Admin@123"), role=RoleEnum.ADMIN)
        manager = User(email="manager@fleettrack.com", full_name="Fleet Manager",
                       hashed_password=hash_password("Manager@123"), role=RoleEnum.FLEET_MANAGER)
        db.add_all([admin, manager])
        db.commit()

        fleets = [
            Fleet(name="Chennai North Fleet", location="Chennai, TN", description="Handles northern Chennai logistics"),
            Fleet(name="Bengaluru Fleet", location="Bengaluru, KA", description="Handles Bengaluru city distribution"),
        ]
        db.add_all(fleets)
        db.commit()

        vehicle_data = [
            ("TN01AB1234", "Tata", "Ace Gold", 2021, FuelType.DIESEL, 1500, fleets[0]),
            ("TN01AB5678", "Ashok Leyland", "Dost+", 2022, FuelType.DIESEL, 1750, fleets[0]),
            ("TN02CD1111", "Mahindra", "Bolero Pickup", 2020, FuelType.DIESEL, 1200, fleets[0]),
            ("TN02CD2222", "Tata", "407 Gold", 2023, FuelType.DIESEL, 2500, fleets[0]),
            ("TN03EF3333", "Piaggio", "Ape Xtra", 2021, FuelType.CNG, 500, fleets[0]),
            ("KA05GH4444", "Mahindra", "Treo Zor", 2022, FuelType.ELECTRIC, 550, fleets[1]),
            ("KA05GH5555", "Tata", "Intra V30", 2023, FuelType.DIESEL, 1600, fleets[1]),
            ("KA06IJ6666", "Ashok Leyland", "Bada Dost", 2021, FuelType.DIESEL, 1900, fleets[1]),
            ("KA06IJ7777", "Force", "Trump 40", 2020, FuelType.DIESEL, 2200, fleets[1]),
            ("KA07KL8888", "Tata", "Ace EV", 2024, FuelType.ELECTRIC, 600, fleets[1]),
        ]
        vehicles = []
        for reg, manu, model, year, fuel, cap, fleet in vehicle_data:
            v = Vehicle(registration_number=reg, manufacturer=manu, model=model, year=year,
                        fuel_type=fuel, capacity=cap, status=VehicleStatus.AVAILABLE, fleet_id=fleet.id)
            vehicles.append(v)
        db.add_all(vehicles)
        db.commit()

        driver_data = [
            ("Ravi Kumar", "9876543210", "TNLIC0001", 5),
            ("Suresh Babu", "9876543211", "TNLIC0002", 8),
            ("Anitha R", "9876543212", "TNLIC0003", 3),
            ("Vignesh S", "9876543213", "TNLIC0004", 6),
            ("Karthik M", "9876543214", "KALIC0005", 4),
            ("Priya D", "9876543215", "KALIC0006", 7),
            ("Manoj T", "9876543216", "KALIC0007", 2),
            ("Deepa N", "9876543217", "KALIC0008", 9),
        ]
        drivers = [Driver(name=n, phone=p, license_number=l, years_of_experience=y, status=DriverStatus.AVAILABLE)
                   for n, p, l, y in driver_data]
        db.add_all(drivers)
        db.commit()

        statuses = [TripStatus.COMPLETED, TripStatus.COMPLETED, TripStatus.COMPLETED, TripStatus.COMPLETED,
                    TripStatus.COMPLETED, TripStatus.COMPLETED, TripStatus.ONGOING, TripStatus.ONGOING,
                    TripStatus.SCHEDULED, TripStatus.SCHEDULED, TripStatus.SCHEDULED, TripStatus.CANCELLED,
                    TripStatus.COMPLETED, TripStatus.COMPLETED, TripStatus.SCHEDULED]
        routes = [("Chennai", "Coimbatore"), ("Chennai", "Madurai"), ("Chennai", "Trichy"),
                  ("Bengaluru", "Mysuru"), ("Bengaluru", "Hubli"), ("Bengaluru", "Mangaluru")]

        trips = []
        base_date = datetime(2026, 6, 1)
        for i, status in enumerate(statuses):
            vehicle = vehicles[i % len(vehicles)]
            driver = drivers[i % len(drivers)]
            source, dest = routes[i % len(routes)]
            start = base_date + timedelta(days=i * 2)
            end = start + timedelta(hours=6) if status in (TripStatus.COMPLETED,) else None
            trip = Trip(fleet_id=vehicle.fleet_id, vehicle_id=vehicle.id, driver_id=driver.id,
                       source=source, destination=dest, start_date=start, end_date=end,
                       distance=round(150 + i * 23.5, 1), status=status)
            trips.append(trip)

        # Ensure only one ongoing trip per driver/vehicle: reassign clashing ongoing trips
        seen_ongoing_drivers, seen_ongoing_vehicles = set(), set()
        for trip in trips:
            if trip.status == TripStatus.ONGOING:
                if trip.driver_id in seen_ongoing_drivers or trip.vehicle_id in seen_ongoing_vehicles:
                    trip.status = TripStatus.SCHEDULED
                else:
                    seen_ongoing_drivers.add(trip.driver_id)
                    seen_ongoing_vehicles.add(trip.vehicle_id)

        db.add_all(trips)
        db.commit()

        for trip in trips:
            if trip.status == TripStatus.ONGOING:
                v = next(x for x in vehicles if x.id == trip.vehicle_id)
                d = next(x for x in drivers if x.id == trip.driver_id)
                v.status = VehicleStatus.IN_TRIP
                d.status = DriverStatus.ON_TRIP
        db.commit()

        print("Seed data created: 2 fleets, 10 vehicles, 8 drivers, 15 trips, 2 users.")
        print("Admin login: admin@fleettrack.com / Admin@123")
        print("Manager login: manager@fleettrack.com / Manager@123")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
