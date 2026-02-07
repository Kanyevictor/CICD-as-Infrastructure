from flask import Flask, render_template, request, jsonify
import requests
import os 
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv('WEATHER_API_KEY')
BASE_URL = 'http://api.weatherapi.com/v1/current.json'

def get_weather_data(city):
    """Fetch data from WeatherAPI"""
    try: 
        params = {
            'key': API_KEY,
            'q': city,
            'aqi': 'no'
        }
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e: 
        print(f"API Error: {e}")
        return None 

def format_weather_data(data):
    """Format the raw API data"""
    if not data:
        return None 
    
    return {
        'city': data['location']['name'],          
        'country': data['location']['country'],        
        'temperature': round(data['current']['temp_c']),      
        'feels_like': round(data['current']['feelslike_c']),  
        'description': data['current']['condition']['text'],  
        'icon': data['current']['condition']['icon'],         
        'humidity': data['current']['humidity'],              
        'pressure': data['current']['pressure_mb'],           
        'wind_speed': round(data['current']['wind_kph'], 1), 
        'visibility': data['current']['vis_km'],              
        'sunrise': 'N/A',
        'sunset': 'N/A'
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    city = request.form.get('city', '').strip()
    
    if not city:
        return jsonify({'error': 'Please enter a city name'}), 400
    
    raw_data = get_weather_data(city)
    
    if not raw_data:
        return jsonify({'error': f'Could not find weather data for "{city}"'}), 404
    
    weather_data = format_weather_data(raw_data)
    return jsonify(weather_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)