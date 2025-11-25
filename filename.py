import requests
import functions as Geocode
# File check functions


# Variables
Key = '33fad566d5ab9cf126dc00243f874d15'

# Geocoding Setup
countryCode = input("Enter the country code of your country (ex: US):")
Zip = input("Enter the zip code of your city:")
City = Geocode.City(Key, countryCode, Zip)
lat = Geocode.Latitude(Key, countryCode, Zip)
lon = Geocode.Longitude(Key, countryCode, Zip)

CurrAirPol = f'http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={Key}'

AQI = Geocode.CurrentAirPollution(CurrAirPol)
print(AQI)
