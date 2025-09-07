from ninja import NinjaAPI, Schema
from .models import ParkingSpot, Car
from typing import List, Optional

api = NinjaAPI()

# Schemas
class CarSchema(Schema):
    carid: int
    licenseplate: str
    color: str
    model: str
    modelyear: int
    occupation_status: str
    parkingspot: Optional[int]
    timestamp: str

class ParkingSpotSchema(Schema):
    parkingspotid: int
    parkingspottype: str
    currently_occupied: bool


# Routes
@api.get("/parkingspots", response=List[ParkingSpotSchema])
def list_parking_spots(request):
    spots = ParkingSpot.objects.all()
    return [
        {
            "parkingspotid": spot.parkingspotid,
            "parkingspottype": spot.parkingspottype,
            "currently_occupied": spot.currently_occupied(),
        }
        for spot in spots
    ]


@api.get("/cars", response=List[CarSchema])
def list_cars(request):
    return list(Car.objects.all())
