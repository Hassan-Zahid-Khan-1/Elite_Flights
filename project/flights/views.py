from django.shortcuts import render,redirect
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
import json
from .models import Destination, FlightDeal,  FlightSearch
from django.core.mail import send_mail


def home(request):
    """Main homepage view with all sections"""
    # Get flight deals for carousel
    flight_deals = FlightDeal.objects.filter(is_active=True).select_related('destination')[:6]
    
    # Get last minute deals
    last_minute_deals = FlightDeal.objects.filter(
        is_active=True, 
        is_last_minute=True
    ).select_related('destination')[:4]
    
    # Get popular destinations by continent
    continents = ['Asia', 'Africa', 'Europe', 'North America', 'South America', 'Oceania']
    popular_destinations = {}
    for continent in continents:
        popular_destinations[continent] = Destination.objects.filter(
            continent=continent
        )[:4]
    
    # Get Umrah packages
    # hotels_data=Hotels.objects.all() 
    
    # Regional destinations for flight deals section
    regional_destinations = {
        'Australia': ['Brisbane', 'Melbourne', 'Sydney', 'Perth', 'Adelaide', 'Darwin'],
        'United States': ['New York', 'Orlando', 'Las Vegas', 'Los Angeles', 'Miami', 'San Francisco'],
        'Thailand': ['Bangkok', 'Phuket', 'Krabi', 'Chiang Mai', 'Koh Samui', 'Pattaya'],
        'Saudi Arabia': ['Riyadh', 'Jeddah', 'Medina', 'Dammam', 'Mecca', 'Tabuk'],
        'Canada': ['Toronto', 'Vancouver', 'Montreal', 'Calgary', 'Ottawa', 'Edmonton'],
        'New Zealand': ['Auckland', 'Wellington', 'Christchurch', 'Queenstown', 'Hamilton', 'Dunedin'],
        'Bangladesh': ['Dhaka', 'Chittagong', 'Sylhet', 'Rajshahi', 'Khulna', 'Barisal'],
        'Zimbabwe': ['Harare', 'Bulawayo', 'Mutare', 'Gweru', 'Kwekwe', 'Kadoma'],
        'China': ['Beijing', 'Shanghai', 'Guangzhou', 'Shenzhen', 'Chengdu', 'Hangzhou']
    }
    
    # Flight destinations for dropdown
    flight_destinations = ['Banjul', 'Delhi', 'Harare', 'New York', 'Accra', 'Guangzhou', 'Lagos', 'Cape Town', 'Nairobi', 'Mogadishu']
    
    # Business class destinations for dropdown
    business_destinations = ['Bangkok', 'Sydney', 'Phuket', 'Melbourne', 'Johannesburg', 'Dubai', 'Brisbane', 'Orlando', 'Perth', 'Tokyo']
    
    context = {
        'flight_deals': flight_deals,
        'last_minute_deals': last_minute_deals,
        'popular_destinations': popular_destinations,
        # 'hotel_data':hotels_data,
        'regional_destinations': regional_destinations,
        'continents': continents,
        'flight_destinations': flight_destinations,
        'business_destinations': business_destinations,
    }
    
    return render(request, 'flights/home.html', context)


@method_decorator(csrf_exempt, name='dispatch')
class FlightSearchView(View):
    """Handle flight search requests"""
    
    def post(self, request):
        try:
            data = json.loads(request.body)
            
            # Create flight search record
            flight_search = FlightSearch.objects.create(
                trip_type=data.get('trip_type', 'return'),
                flying_from=data.get('flying_from', ''),
                going_to=data.get('going_to', ''),
                departure_date=data.get('departure_date'),
                return_date=data.get('return_date'),
                passengers=data.get('passengers', '1 Adult, Economy'),
                user=request.user if request.user.is_authenticated else None
            )
            
            return JsonResponse({
                'success': True,
                'message': 'Flight search saved successfully',
                'search_id': flight_search.id
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            }, status=400)


def destinations_by_continent(request, continent):
    """Get destinations filtered by continent"""
    destinations = Destination.objects.filter(continent=continent)
    return render(request, 'flights/destinations.html', {
        'destinations': destinations,
        'continent': continent
    })
def destination_detail(request, destination_name):
    """Destination detail page similar to travelhouseuk.co.uk"""
    destination = get_object_or_404(Destination, name__iexact=destination_name)
    
    # Get related flight deals
    flight_deals = FlightDeal.objects.filter(
        destination=destination,
        is_active=True
    )
    
    context = {
        'destination': destination,
        'flight_deals': flight_deals,
    }
    
    return render(request, 'flights/destination_detail.html', context)


def business_class(request):
    """Business class flights main page"""
    business_destinations = Destination.objects.filter(is_business_class=True)
    
    context = {
        'business_destinations': business_destinations,
    }
    
    return render(request, 'flights/business_class.html', context)


def business_class_detail(request, destination_name):
    """Business class destination detail page"""
    destination = get_object_or_404(Destination, name__iexact=destination_name, is_business_class=True)
    
    context = {
        'destination': destination,
    }
    
    return render(request, 'flights/business_class_detail.html', context)


def hotels(request):
    """Hotels page"""
    return render(request, 'flights/hotels.html')


def holidays(request):
    """Holidays page"""
    return render(request, 'flights/holidays.html')


def terms(request):
    """Terms & Conditions page"""
    return render(request, 'flights/terms.html')


def about(request):
    """About Us page"""
    return render(request, 'flights/about.html')


def contact(request):
    """Contact Us page"""
    return render(request, 'flights/contact.html')


def book_now(request,id):
     
     if request.method == "POST":
        try:
            # Get data from form POST (not JSON)
            tripType = request.POST.get("tripType")
            origin = request.POST.get("origin")
            destination = request.POST.get("destination")
            departureDate = request.POST.get("departureDate")
            returnDate = request.POST.get("returnDate") or None
            adults = request.POST.get("adults", 1)
            children = request.POST.get("children", 0)
            flightClass = request.POST.get("class", "economy")

            directFlights = bool(request.POST.get("directFlights"))
            flexibleDates = bool(request.POST.get("flexibleDates"))
            includeNearbyAirports = bool(request.POST.get("includeNearbyAirports"))
            print(tripType,origin,destination,departureDate,returnDate,adults,children,flightClass,directFlights,flexibleDates,includeNearbyAirports)
            
            
            
            # Email content
            subject = "New Flight Booking Request"
            message = f"""
            ✈️ New Flight Booking Received:

            Trip Type: {tripType}
            From: {origin}
            To: {destination}
            Departure Date: {departureDate}
            Return Date: {returnDate}
            
            Adults: {adults}
            Children: {children}
            Class: {flightClass}
            
            Direct Flights Only: {directFlights}
            Flexible Dates: {flexibleDates}
            Include Nearby Airports: {includeNearbyAirports}
            """
            
            
            # Send email
            send_mail(
                subject,
                message,
                "",         # From email
                [""],   # To email
                fail_silently=False,
            )
            return redirect('/home')
        except Exception as e:
            return json({"error": str(e)})
     return render(request,'flights/booking_form.html')
 
def holidays_book_now(request):
    return render(request,"flights/holiday_form.html")


def flights(request):
     # Business class destinations for dropdown
    business_destinations = ['Bangkok', 'Sydney', 'Phuket', 'Melbourne', 'Johannesburg', 'Dubai', 'Brisbane', 'Orlando', 'Perth', 'Tokyo']
    return render(request,'flights/flights.html',context={"business_destinations":business_destinations}) 