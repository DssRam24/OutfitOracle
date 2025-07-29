import os
import requests
from datetime import datetime, timedelta

class WeatherService:
    """Weather service for outfit recommendations"""
    
    def __init__(self):
        self.api_key = os.environ.get('OPENWEATHER_API_KEY', 'demo_key')
        self.base_url = 'http://api.openweathermap.org/data/2.5'
    
    def get_current_weather(self, city='New York'):
        """Get current weather conditions"""
        if self.api_key == 'demo_key':
            return self.get_mock_weather()
        
        try:
            url = f"{self.base_url}/weather"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'temperature': data['main']['temp'],
                    'condition': data['weather'][0]['main'].lower(),
                    'description': data['weather'][0]['description'],
                    'humidity': data['main']['humidity'],
                    'feels_like': data['main']['feels_like']
                }
            else:
                return self.get_mock_weather()
                
        except Exception as e:
            print(f"Weather service error: {e}")
            return self.get_mock_weather()
    
    def get_weekly_forecast(self, city='New York'):
        """Get 7-day weather forecast"""
        if self.api_key == 'demo_key':
            return self.get_mock_weekly_forecast()
        
        try:
            url = f"{self.base_url}/forecast"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                daily_forecasts = []
                
                # Group by days and get daily summary
                current_date = None
                daily_temps = []
                daily_conditions = []
                
                for item in data['list'][:40]:  # 5 days * 8 (3-hour intervals)
                    forecast_date = datetime.fromtimestamp(item['dt']).date()
                    
                    if current_date != forecast_date:
                        if current_date is not None and daily_temps:
                            daily_forecasts.append({
                                'date': current_date,
                                'temp_high': max(daily_temps),
                                'temp_low': min(daily_temps),
                                'condition': max(set(daily_conditions), key=daily_conditions.count),
                                'weather_category': self.categorize_weather(
                                    max(daily_temps), max(set(daily_conditions), key=daily_conditions.count)
                                )
                            })
                        
                        current_date = forecast_date
                        daily_temps = []
                        daily_conditions = []
                    
                    daily_temps.append(item['main']['temp'])
                    daily_conditions.append(item['weather'][0]['main'].lower())
                
                # Add the last day
                if daily_temps:
                    daily_forecasts.append({
                        'date': current_date,
                        'temp_high': max(daily_temps),
                        'temp_low': min(daily_temps),
                        'condition': max(set(daily_conditions), key=daily_conditions.count),
                        'weather_category': self.categorize_weather(
                            max(daily_temps), max(set(daily_conditions), key=daily_conditions.count)
                        )
                    })
                
                return daily_forecasts[:7]  # Return 7 days
            else:
                return self.get_mock_weekly_forecast()
                
        except Exception as e:
            print(f"Weekly forecast error: {e}")
            return self.get_mock_weekly_forecast()
    
    def categorize_weather(self, temperature, condition):
        """Categorize weather for outfit selection"""
        if temperature >= 25:
            return 'hot'
        elif temperature >= 20:
            return 'warm'
        elif temperature >= 15:
            return 'mild'
        elif temperature >= 10:
            return 'cool'
        else:
            return 'cold'
    
    def get_weather_outfit_guidance(self, weather_category, condition):
        """Get outfit guidance based on weather"""
        guidance = {
            'hot': {
                'fabric': 'Light, breathable fabrics like cotton or linen',
                'colors': 'Light colors to reflect heat',
                'layers': 'Minimal layering, focus on sun protection',
                'accessories': 'Sunglasses, light watch'
            },
            'warm': {
                'fabric': 'Cotton, light wool blends',
                'colors': 'Medium to light colors',
                'layers': 'Light jacket or blazer for AC',
                'accessories': 'Standard accessories'
            },
            'mild': {
                'fabric': 'Cotton, wool blends, light knits',
                'colors': 'Any colors work well',
                'layers': 'Light sweater or blazer',
                'accessories': 'Full range of accessories'
            },
            'cool': {
                'fabric': 'Wool, heavier cotton, knits',
                'colors': 'Darker colors retain heat',
                'layers': 'Sweater, jacket, or coat',
                'accessories': 'Scarf, gloves if needed'
            },
            'cold': {
                'fabric': 'Wool, cashmere, heavy fabrics',
                'colors': 'Dark colors for heat retention',
                'layers': 'Multiple layers, heavy coat',
                'accessories': 'Scarf, gloves, warm hat'
            }
        }
        
        base_guidance = guidance.get(weather_category, guidance['mild'])
        
        # Adjust for specific conditions
        if 'rain' in condition:
            base_guidance['special'] = 'Umbrella, water-resistant fabrics'
        elif 'snow' in condition:
            base_guidance['special'] = 'Waterproof shoes, warm layers'
        elif 'wind' in condition:
            base_guidance['special'] = 'Wind-resistant outer layer'
        
        return base_guidance
    
    def get_mock_weather(self):
        """Mock weather data for demo purposes"""
        return {
            'temperature': 22,
            'condition': 'clear',
            'description': 'clear sky',
            'humidity': 60,
            'feels_like': 24
        }
    
    def get_mock_weekly_forecast(self):
        """Mock weekly forecast for demo purposes"""
        base_date = datetime.now().date()
        conditions = ['clear', 'clouds', 'rain', 'clear', 'clouds', 'clear', 'clear']
        temps_high = [25, 23, 18, 26, 24, 27, 28]
        temps_low = [18, 16, 12, 19, 17, 20, 21]
        
        forecast = []
        for i in range(7):
            date = base_date + timedelta(days=i)
            temp_high = temps_high[i]
            condition = conditions[i]
            
            forecast.append({
                'date': date,
                'temp_high': temp_high,
                'temp_low': temps_low[i],
                'condition': condition,
                'weather_category': self.categorize_weather(temp_high, condition)
            })
        
        return forecast
