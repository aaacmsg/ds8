from django.db import models

# Create your models here.

class ParkingSpot(models.Model):
    TYPE_CHOICES = [
        ('compact', 'Compact'),
        ('large', 'Large'),
        ('handicap', 'Handicap'),
        ('electric', 'Electric'),
    ]

    parkingspotid = models.AutoField(primary_key=True)
    parkingspottype = models.CharField(max_length=20, choices=TYPE_CHOICES)
    
    def currently_occupied(self):
        return self.cars.filter(occupation_status='parked').exists()

    def __str__(self):
        return f"{self.parkingspottype} Spot #{self.parkingspotid}"


class Car(models.Model):
    OCCUPATION_STATUS_CHOICES = [
        ('entering', 'Entering'),
        ('parked', 'Parked'),
        ('leaving', 'Leaving'),
    ]

    carid = models.AutoField(primary_key=True)
    licenseplate = models.CharField(max_length=20)
    color = models.CharField(max_length=20)
    model = models.CharField(max_length=50)
    modelyear = models.IntegerField()
    occupation_status = models.CharField(max_length=10, choices=OCCUPATION_STATUS_CHOICES)

    # Link to ParkingSpot
    parkingspot = models.ForeignKey(ParkingSpot, related_name="cars", null=True, blank=True, on_delete=models.SET_NULL)

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.licenseplate} ({self.occupation_status})"
