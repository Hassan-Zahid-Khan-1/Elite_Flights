from django.db import models
from django.contrib.auth.models import User


class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    continent = models.CharField(max_length=50)
    image_url = models.URLField()
    is_business_class = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    highlights = models.JSONField(default=list, blank=True)
    best_time_to_visit = models.CharField(max_length=200, blank=True)
    flight_duration = models.CharField(max_length=100, blank=True)
    visa_requirements = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}, {self.country}"


class FlightDeal(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    route = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=0)
    currency = models.CharField(max_length=3, default='GBP')
    is_active = models.BooleanField(default=True)
    is_last_minute = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.route} - £{self.price}"

    @property
    def formatted_price(self):
        return f"£{self.price}"





class FlightSearch(models.Model):
    TRIP_TYPES = [
        ('return', 'Return'),
        ('oneway', 'One Way'),
    ]
    
    trip_type = models.CharField(max_length=10, choices=TRIP_TYPES, default='return')
    flying_from = models.CharField(max_length=100)
    going_to = models.CharField(max_length=100)
    departure_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    passengers = models.CharField(max_length=100, default='1 Adult, Economy')
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.flying_from} → {self.going_to}"
    
    
   
    