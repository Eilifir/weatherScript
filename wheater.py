#Code by: Eilifir
#feel free to grab if anything is useful to ya
#------------pip installation-----------------
#!pip install openmeteo-requests
#!pip install geopy
#-----------------import---------------------
import openmeteo_requests
from openmeteo_sdk.Variable import Variable
from geopy.geocoders import Nominatim
from datetime import datetime, timezone, timedelta

#----------------------variables----------------------
print("Enter your city (Format City name, Country):") 
cityName = input() 
loc = Nominatim(user_agent="GetLoc") 
getLoc = loc.geocode(cityName)
om = openmeteo_requests.Client()
params = {
    "latitude": getLoc.latitude,
    "longitude": getLoc.longitude,
    "hourly": ["temperature_2m", "precipitation", "wind_speed_10m"],
    "current": ["temperature_2m", "relative_humidity_2m"],
    "timezone": "auto"
}
offset = response.UtcOffsetSeconds()
local_tz = timezone(timedelta(seconds=offset))
utc_dt = datetime.fromtimestamp(current.Time(), tz=timezone.utc)
local_dt = utc_dt.astimezone(local_tz)
responses = om.weather_api("https://api.open-meteo.com/v1/forecast", params=params)
response = responses[0]
latitud = response.Latitude()
longitud = response.Longitude()
ns = "N" if latitud >= 0 else "S"
ew = "E" if longitud >= 0 else "W"
print(f"Coordinates {abs(latitud):.3f}°{ns} {abs(longitud):.3f}°{ew}")


print(f"Elevation {response.Elevation()} m asl")
print(f"Timezone {response.Timezone()} {response.TimezoneAbbreviation()}")
print(f"Timezone difference to GMT+0 {offset/3600} ")

# Current values
current = response.Current()
current_variables = list(map(lambda i: current.Variables(i), range(0, current.VariablesLength())))
current_temperature_2m = next(filter(lambda x: x.Variable() == Variable.temperature and x.Altitude() == 2, current_variables))
current_relative_humidity_2m = next(filter(lambda x: x.Variable() == Variable.relative_humidity and x.Altitude() == 2, current_variables))

print(f"Last time that the measurement was taken {local_dt.strftime("%Y-%m-%d %H:%M")}")
print(f"Current temperature_2m {current_temperature_2m.Value():2f}")
print(f"Current relative_humidity_2m {current_relative_humidity_2m.Value()}")
