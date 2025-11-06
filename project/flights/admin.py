from django.contrib import admin
from .models import Destination, FlightDeal, FlightSearch


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'continent', 'created_at']
    list_filter = ['continent', 'country']
    search_fields = ['name', 'country']


@admin.register(FlightDeal)
class FlightDealAdmin(admin.ModelAdmin):
    list_display = ['route', 'formatted_price', 'is_active', 'is_last_minute', 'created_at']
    list_filter = ['is_active', 'is_last_minute', 'destination__continent']
    search_fields = ['route', 'destination__name']




@admin.register(FlightSearch)
class FlightSearchAdmin(admin.ModelAdmin):
    list_display = ['flying_from', 'going_to', 'trip_type', 'departure_date', 'created_at']
    list_filter = ['trip_type', 'departure_date']
    search_fields = ['flying_from', 'going_to']
    
# admin.site.register(Hotels)  
