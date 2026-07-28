from pydantic import BaseModel

class DashboardStats(BaseModel):
    total_fleets: int
    total_vehicles: int
    total_drivers: int
    available_vehicles: int
    ongoing_trips: int
    completed_trips: int
