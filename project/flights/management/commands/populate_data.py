from django.core.management.base import BaseCommand
from flights.models import Destination, FlightDeal, UmrahPackage


class Command(BaseCommand):
    help = 'Populate the database with sample flight data'

    def handle(self, *args, **options):
        self.stdout.write('Populating database with sample data...')
        
        # Create destinations
        destinations_data = [
            # Asia
            {'name': 'Tokyo', 'country': 'Japan', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/161251/senso-ji-temple-japan-kyoto-landmark-161251.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Manila', 'country': 'Philippines', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/2506923/pexels-photo-2506923.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Doha', 'country': 'Qatar', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/3243090/pexels-photo-3243090.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Singapore', 'country': 'Singapore', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/2031706/pexels-photo-2031706.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # Africa
            {'name': 'Cairo', 'country': 'Egypt', 'continent': 'Africa', 'image_url': 'https://images.pexels.com/photos/71241/pyramid-egypt-landscape-desert-71241.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Lagos', 'country': 'Nigeria', 'continent': 'Africa', 'image_url': 'https://images.pexels.com/photos/3889927/pexels-photo-3889927.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Cape Town', 'country': 'South Africa', 'continent': 'Africa', 'image_url': 'https://images.pexels.com/photos/259447/pexels-photo-259447.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Marrakech', 'country': 'Morocco', 'continent': 'Africa', 'image_url': 'https://images.pexels.com/photos/739407/pexels-photo-739407.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # Europe
            {'name': 'Paris', 'country': 'France', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/161853/eiffel-tower-paris-france-tower-161853.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Rome', 'country': 'Italy', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/2064827/pexels-photo-2064827.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Barcelona', 'country': 'Spain', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/1388030/pexels-photo-1388030.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Amsterdam', 'country': 'Netherlands', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/1388030/pexels-photo-1388030.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # North America
            {'name': 'New York', 'country': 'USA', 'continent': 'North America', 'image_url': 'https://images.pexels.com/photos/466685/pexels-photo-466685.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Los Angeles', 'country': 'USA', 'continent': 'North America', 'image_url': 'https://images.pexels.com/photos/442559/pexels-photo-442559.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Toronto', 'country': 'Canada', 'continent': 'North America', 'image_url': 'https://images.pexels.com/photos/1519088/pexels-photo-1519088.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Vancouver', 'country': 'Canada', 'continent': 'North America', 'image_url': 'https://images.pexels.com/photos/1519088/pexels-photo-1519088.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # South America
            {'name': 'São Paulo', 'country': 'Brazil', 'continent': 'South America', 'image_url': 'https://images.pexels.com/photos/373893/pexels-photo-373893.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Buenos Aires', 'country': 'Argentina', 'continent': 'South America', 'image_url': 'https://images.pexels.com/photos/373893/pexels-photo-373893.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # Oceania
            {'name': 'Sydney', 'country': 'Australia', 'continent': 'Oceania', 'image_url': 'https://images.pexels.com/photos/995765/pexels-photo-995765.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Auckland', 'country': 'New Zealand', 'continent': 'Oceania', 'image_url': 'https://images.pexels.com/photos/995765/pexels-photo-995765.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # Last minute deals
            {'name': 'Helsinki', 'country': 'Finland', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/1891234/pexels-photo-1891234.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Milan', 'country': 'Italy', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/1797161/pexels-photo-1797161.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Athens', 'country': 'Greece', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/1010657/pexels-photo-1010657.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Prague', 'country': 'Czech Republic', 'continent': 'Europe', 'image_url': 'https://images.pexels.com/photos/161901/prague-czech-republic-city-architecture-161901.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            
            # Additional destinations for carousel
            {'name': 'Harare', 'country': 'Zimbabwe', 'continent': 'Africa', 'image_url': 'https://images.pexels.com/photos/3889927/pexels-photo-3889927.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Dubai', 'country': 'UAE', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/1470405/pexels-photo-1470405.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Mumbai', 'country': 'India', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/2363/india-gate-monument-new-delhi.jpg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
            {'name': 'Bangkok', 'country': 'Thailand', 'continent': 'Asia', 'image_url': 'https://images.pexels.com/photos/1007657/pexels-photo-1007657.jpeg?auto=compress&cs=tinysrgb&w=400&h=300&fit=crop'},
        ]
        
        for dest_data in destinations_data:
            destination, created = Destination.objects.get_or_create(
                name=dest_data['name'],
                country=dest_data['country'],
                defaults=dest_data
            )
            if created:
                self.stdout.write(f'Created destination: {destination}')
        
        # Create flight deals
        flight_deals_data = [
            {'route': 'London → Harare', 'price': 481.32, 'destination_name': 'Harare'},
            {'route': 'London → Dubai', 'price': 325.99, 'destination_name': 'Dubai'},
            {'route': 'London → Mumbai', 'price': 412.50, 'destination_name': 'Mumbai'},
            {'route': 'London → Bangkok', 'price': 389.75, 'destination_name': 'Bangkok'},
            {'route': 'London → New York', 'price': 298.40, 'destination_name': 'New York'},
            {'route': 'London → Sydney', 'price': 567.20, 'destination_name': 'Sydney'},
        ]
        
        for deal_data in flight_deals_data:
            try:
                destination = Destination.objects.get(name=deal_data['destination_name'])
                deal, created = FlightDeal.objects.get_or_create(
                    route=deal_data['route'],
                    defaults={
                        'destination': destination,
                        'price': deal_data['price'],
                        'is_active': True
                    }
                )
                if created:
                    self.stdout.write(f'Created flight deal: {deal}')
            except Destination.DoesNotExist:
                self.stdout.write(f'Destination not found: {deal_data["destination_name"]}')
        
        # Create last minute deals
        last_minute_data = [
            {'route': 'London → Helsinki', 'price': 187.00, 'destination_name': 'Helsinki'},
            {'route': 'London → Milan', 'price': 156.00, 'destination_name': 'Milan'},
            {'route': 'London → Athens', 'price': 203.00, 'destination_name': 'Athens'},
            {'route': 'London → Prague', 'price': 142.00, 'destination_name': 'Prague'},
        ]
        
        for deal_data in last_minute_data:
            try:
                destination = Destination.objects.get(name=deal_data['destination_name'])
                deal, created = FlightDeal.objects.get_or_create(
                    route=deal_data['route'],
                    defaults={
                        'destination': destination,
                        'price': deal_data['price'],
                        'is_active': True,
                        'is_last_minute': True
                    }
                )
                if created:
                    self.stdout.write(f'Created last minute deal: {deal}')
            except Destination.DoesNotExist:
                self.stdout.write(f'Destination not found: {deal_data["destination_name"]}')
        
        # Create Umrah packages
        umrah_packages_data = [
            {
                'package_type': '3_star',
                'price': 899.00,
                'features': ['Economy flights', '3-star hotel', 'Shared transport', 'Basic meals'],
                'is_popular': False
            },
            {
                'package_type': '4_star',
                'price': 1299.00,
                'features': ['Premium economy', '4-star hotel', 'Private transport', 'Full board meals'],
                'is_popular': True
            },
            {
                'package_type': '5_star',
                'price': 1899.00,
                'features': ['Business class', '5-star hotel', 'VIP transport', 'Premium dining'],
                'is_popular': False
            }
        ]
        
        for package_data in umrah_packages_data:
            package, created = UmrahPackage.objects.get_or_create(
                package_type=package_data['package_type'],
                defaults=package_data
            )
            if created:
                self.stdout.write(f'Created Umrah package: {package}')
        
        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data!'))