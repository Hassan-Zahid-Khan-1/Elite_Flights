from django.urls import path
from . import views

app_name = 'flights'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.FlightSearchView.as_view(), name='flight_search'),
    path('destinations/<str:continent>/', views.destinations_by_continent, name='destinations_by_continent'),
    path('destination/<str:destination_name>/', views.destination_detail, name='destination_detail'),
    path('business-class/', views.business_class, name='business_class'),
    path('business-class/<str:destination_name>/', views.business_class_detail, name='business_class_detail'),
    path('hotels/', views.hotels, name='hotels'),
    path('holidays/', views.holidays, name='holidays'),
    path('terms/', views.terms, name='terms'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('book_now/<int:id>',views.book_now,name="book_now"),
    path('holidays_book_now/',views.holidays_book_now,name="holidays_book_now"),
    path('flights/',views.flights,name='flights')
]