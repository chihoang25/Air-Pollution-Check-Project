import requests
from datetime import datetime, timedelta

OpenWeatherKey = '33fad566d5ab9cf126dc00243f874d15' 
Key = OpenWeatherKey

def City(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    response = requests.get(Geocoding).json()
    print(f"Are you trying to access the data of {response['name']}")
    return response['name']


def Latitude(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    response = requests.get(Geocoding).json()
    return response['lat']


def Longitude(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    response = requests.get(Geocoding).json()
    return response['lon']


def CurrentAirPollution(Path):
    response = requests.get(Path).json()
    AQI = response['list'][0]['main']['aqi']

    CO = response['list'][0]['components']['co']
    print(f'Carbon Monoxide = {CO}')

    NO = response['list'][0]['components']['no']
    print(f'Nitric Oxide = {NO}')

    NO2 = response['list'][0]['components']['no2']
    print(f'Nitrogen Dioxide = {NO2}')

    O3 = response['list'][0]['components']['o3']
    print(f'Trioxygen = {O3}')

    SO2 = response['list'][0]['components']['so2']
    print(f'Sulfur Dioxide = {SO2}')

    PM = response['list'][0]['components']['pm2_5']
    print(f'Dangerous: PM2.5 = {PM}')

    PM10 = response['list'][0]['components']['pm10']
    print(f'Dangerous: PM10, Particulate Matter = {PM10}')

    NH3 = response['list'][0]['components']['nh3']
    print(f'Azane = {NH3}')

    if AQI >= 1 and AQI <= 3:
        return f"Bad Air Quality, Air Quality = {AQI}"
    elif AQI >= 4 and AQI <= 6:
        return f"Moderate Air Quality, Air Quality = {AQI}"
    elif AQI >= 7 and AQI <= 9:
        return f"High Air Quality, Air Quality = {AQI}"
    else:
        return f"Very High Air Quality, Air Quality = 10"

countryCode = input("Enter the country code of your country (e.g., US):")
Zip = input("Enter the zip code of your city:")

print("\n--- Running Geocoding and Air Pollution Check ---")

# Calling functions defined in Section 2
City_name = City(Key, countryCode, Zip)
lat = Latitude(Key, countryCode, Zip)
lon = Longitude(Key, countryCode, Zip)

# Error check 
if lat is None or lon is None:
    print("\n*** ERROR: Cannot proceed without valid coordinates. Please fix your input. ***")
    exit() 

# 1. Fetch Current Air Pollution
AIR_POL_CURRENT_URL = f'http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={Key}'
print("\n--- Current Air Pollution Details ---")
AQI_result_original_format = CurrentAirPollution(AIR_POL_CURRENT_URL)
print(AQI_result_original_format)

# 2. Check for Warning
if "Bad Air Quality" in AQI_result_original_format:
    print("\n\033[1;31m!!! CURRENT AIR QUALITY WARNING !!!\033[0m")
    print("The current air quality is reported as Bad (AQI 1-3 in your custom scale).")
    print("ACTION RECOMMENDED: Consider limiting prolonged outdoor exertion.")
    print("-----------------------------------------")
else:
    # Optional: Display a positive status if the warning wasn't triggered
    print("\n[Status] Current Air Quality is Moderate or better.")

def City(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    try:
        response = requests.get(Geocoding).json()
        print(f"Are you trying to access the data of {response['name']}")
        return response['name']
    except Exception:
        return None 


def Latitude(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    try:
        response = requests.get(Geocoding).json()
        return response['lat']
    except Exception:
        return None


def Longitude(Key, countryCode, Zip):
    Geocoding = f'http://api.openweathermap.org/geo/1.0/zip?zip={Zip},{countryCode}&appid={Key}'
    try:
        response = requests.get(Geocoding).json()
        return response['lon']
    except Exception:
        return None


def CurrentAirPollution(Path):
    """Fetches air pollution data and checks AQI against your custom scale."""
    try:
        response = requests.get(Path).json()
    except Exception:
        return "Air Pollution Data Unavailable (Network Error)"
        
    if 'list' not in response or not response['list']:
        return "Air Pollution Data Unavailable (API Error)"

    AQI = response['list'][0]['main']['aqi']

    CO = response['list'][0]['components']['co']
    print(f'Carbon Monoxide = {CO}')

    NO = response['list'][0]['components']['no']
    print(f'Nitric Oxide = {NO}')

    NO2 = response['list'][0]['components']['no2']
    print(f'Nitrogen Dioxide = {NO2}')

    O3 = response['list'][0]['components']['o3']
    print(f'Trioxygen = {O3}')

    SO2 = response['list'][0]['components']['so2']
    print(f'Sulfur Dioxide = {SO2}')

    PM = response['list'][0]['components']['pm2_5']
    print(f'Dangerous: PM2.5 = {PM}')

    PM10 = response['list'][0]['components']['pm10']
    print(f'Dangerous: PM10, Particulate Matter = {PM10}')

    NH3 = response['list'][0]['components']['nh3']
    print(f'Azane = {NH3}')

    # Returns a string that will be used to trigger the warning
    if AQI >= 1 and AQI <= 3:
        return f"Bad Air Quality, Air Quality = {AQI}"
    elif AQI >= 4 and AQI <= 6:
        return f"Moderate Air Quality, Air Quality = {AQI}"
    elif AQI >= 7 and AQI <= 9:
        return f"High Air Quality, Air Quality = {AQI}"
    else:
        return f"Very High Air Quality, Air Quality = 10"

# --- NEW 3. FORECAST FUNCTIONS ---

def get_weather_forecast(lat, lon, Key):
    """Fetches 5-day / 3-hour forecast data in metric units."""
    FORECAST_URL = f'http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={Key}&units=metric'
    try:
        response = requests.get(FORECAST_URL).json()
        if response.get('cod') != '200':
            print(f"Error fetching forecast: {response.get('message', 'Unknown error')}")
            return None
        return response
    except Exception as e:
        print(f"Network error during forecast fetch: {e}")
        return None

def display_2day_forecast(forecast_data):
    """Prints the forecast data, limited to the next 48 hours."""
    print("\n=============================================")
    print("         2-DAY WEATHER FORECAST (48 HOURS)")
    print("=============================================")
    
    forecast_list = forecast_data.get('list', [])
    now = datetime.now()
    # Calculate 48 hours from now
    two_days_later = now + timedelta(days=2)
    
    for item in forecast_list:
        timestamp = datetime.fromtimestamp(item['dt'])
        
        # Stop printing once we exceed the 48-hour limit
        if timestamp > two_days_later:
            break

        time_str = timestamp.strftime('%a, %m/%d %H:%M')
        temp = item['main']['temp']
        description = item['weather'][0]['description']
        wind_speed = item['wind']['speed']
        
        print(f"[{time_str}]")
        print(f"  Temp: {temp:.1f}°C")
        print(f"  Conditions: {description.title()}")
        print(f"  Wind: {wind_speed:.1f} m/s")
        print("-" * 45)
    print("=============================================")


# --- 4. MAIN EXECUTION FLOW ---

# Geocoding Setup
countryCode = input("Enter the country code of your country (e.g., US):")
Zip = input("Enter the zip code of your city:")

print("\n--- Running Geocoding and Air Pollution Check ---")

# Calling functions defined in Section 2
City_name = City(Key, countryCode, Zip)
lat = Latitude(Key, countryCode, Zip)
lon = Longitude(Key, countryCode, Zip)

# Error check 
if lat is None or lon is None:
    print("\n*** ERROR: Cannot proceed without valid coordinates. Please fix your input. ***")
    exit() 

# 1. Fetch Current Air Pollution
AIR_POL_CURRENT_URL = f'http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={Key}'
print("\n--- Current Air Pollution Details ---")
AQI_result_original_format = CurrentAirPollution(AIR_POL_CURRENT_URL)
print(AQI_result_original_format)

# 2. Fetch and Display 2-Day Forecast
weather_forecast = get_weather_forecast(lat, lon, Key)
if weather_forecast:
    display_2day_forecast(weather_forecast)

