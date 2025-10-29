import requests

api_key = "33107798d7055398fdd3aca258931ab5"
api_url = f"http://api.weatherstack.com/current?access_key={api_key}&query=New York"

def fetch_data():
    print("Fetching API Data From WeatherStack API.....")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print(" API Request Response Received Successfully ! ")
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Error Occur: {e}")
        raise


def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-10-17 06:34', 'localtime_epoch': 1760682840, 
'utc_offset': '-4.0'}, 'current': {'observation_time': '10:34 AM', 'temperature': 8, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0008_clear_sky_night.png'], 'weather_descriptions': ['Clear '], 'astro': {'sunrise': '07:10 AM', 'sunset': '06:12 PM', 'moonrise': '03:14 AM', 
'moonset': '04:33 PM', 'moon_phase': 'Waning Crescent', 'moon_illumination': 18}, 'air_quality': {'co': '210.85', 'no2': '14.55', 'o3': '52', 'so2': '4.55', 'pm2_5': '4.85', 'pm10': '4.95', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 20, 'wind_degree': 348, 'wind_dir': 'NNW', 'pressure': 1017, 'precip': 0, 'humidity': 48, 'cloudcover': 0, 'feelslike': 5, 'uv_index': 0, 'visibility': 16, 'is_day': 'no'}}