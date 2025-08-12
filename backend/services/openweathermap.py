"""
OpenWeatherMap Service
Fornece dados meteorológicos complementares
"""

import os
import httpx
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class OpenWeatherMapService:
    """Serviço para integração com OpenWeatherMap API"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHERMAP_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5"
        
        if not self.api_key:
            logger.warning("OPENWEATHERMAP_API_KEY não configurada")
    
    async def get_current_weather(
        self, 
        lat: float, 
        lon: float,
        units: str = "metric"
    ) -> Dict:
        """
        Obtém dados meteorológicos atuais
        
        Args:
            lat: Latitude
            lon: Longitude
            units: Unidades (metric, imperial, kelvin)
        
        Returns:
            Dicionário com dados meteorológicos atuais
        """
        try:
            if not self.api_key:
                return self._get_mock_current_weather(lat, lon, units)
            
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": units,
                "lang": "pt_br"
            }
            
            url = f"{self.base_url}/weather"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar dados da resposta
                weather_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "location": data.get("name", "Localização desconhecida"),
                    "country": data.get("sys", {}).get("country", ""),
                    "timestamp": datetime.fromtimestamp(data.get("dt", 0)).isoformat(),
                    "temperature": {
                        "current": data.get("main", {}).get("temp", 0),
                        "feels_like": data.get("main", {}).get("feels_like", 0),
                        "min": data.get("main", {}).get("temp_min", 0),
                        "max": data.get("main", {}).get("temp_max", 0)
                    },
                    "humidity": data.get("main", {}).get("humidity", 0),
                    "pressure": data.get("main", {}).get("pressure", 0),
                    "wind": {
                        "speed": data.get("wind", {}).get("speed", 0),
                        "direction": data.get("wind", {}).get("deg", 0)
                    },
                    "weather": {
                        "main": data.get("weather", [{}])[0].get("main", ""),
                        "description": data.get("weather", [{}])[0].get("description", ""),
                        "icon": data.get("weather", [{}])[0].get("icon", "")
                    },
                    "visibility": data.get("visibility", 0),
                    "clouds": data.get("clouds", {}).get("all", 0),
                    "units": units,
                    "data_source": "OpenWeatherMap",
                    "raw_data": data
                }
                
                return weather_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API OpenWeatherMap: {e}")
            return self._get_mock_current_weather(lat, lon, units)
        except Exception as e:
            logger.error(f"Erro ao obter dados do OpenWeatherMap: {e}")
            return self._get_mock_current_weather(lat, lon, units)
    
    async def get_forecast(
        self, 
        lat: float, 
        lon: float,
        units: str = "metric"
    ) -> Dict:
        """
        Obtém previsão do tempo para 5 dias
        
        Args:
            lat: Latitude
            lon: Longitude
            units: Unidades (metric, imperial, kelvin)
        
        Returns:
            Dicionário com previsão do tempo
        """
        try:
            if not self.api_key:
                return self._get_mock_forecast(lat, lon, units)
            
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": units,
                "lang": "pt_br"
            }
            
            url = f"{self.base_url}/forecast"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar dados da previsão
                forecast_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "location": data.get("city", {}).get("name", "Localização desconhecida"),
                    "country": data.get("city", {}).get("country", ""),
                    "forecast": self._process_forecast_list(data.get("list", []), units),
                    "units": units,
                    "data_source": "OpenWeatherMap",
                    "timestamp": datetime.now().isoformat()
                }
                
                return forecast_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API OpenWeatherMap: {e}")
            return self._get_mock_forecast(lat, lon, units)
        except Exception as e:
            logger.error(f"Erro ao obter previsão do OpenWeatherMap: {e}")
            return self._get_mock_forecast(lat, lon, units)
    
    async def get_air_pollution(
        self, 
        lat: float, 
        lon: float
    ) -> Dict:
        """
        Obtém dados de poluição do ar
        
        Args:
            lat: Latitude
            lon: Longitude
        
        Returns:
            Dicionário com dados de poluição do ar
        """
        try:
            if not self.api_key:
                return self._get_mock_air_pollution(lat, lon)
            
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key
            }
            
            url = f"{self.base_url}/air_pollution"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar dados de poluição
                pollution_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "timestamp": datetime.now().isoformat(),
                    "aqi": data.get("list", [{}])[0].get("main", {}).get("aqi", 0),
                    "components": data.get("list", [{}])[0].get("components", {}),
                    "data_source": "OpenWeatherMap",
                    "raw_data": data
                }
                
                return pollution_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API OpenWeatherMap: {e}")
            return self._get_mock_air_pollution(lat, lon)
        except Exception as e:
            logger.error(f"Erro ao obter dados de poluição: {e}")
            return self._get_mock_air_pollution(lat, lon)
    
    def _process_forecast_list(self, forecast_list: List[Dict], units: str) -> List[Dict]:
        """Processa lista de previsões da API"""
        processed_forecasts = []
        
        for item in forecast_list:
            forecast = {
                "timestamp": datetime.fromtimestamp(item.get("dt", 0)).isoformat(),
                "temperature": {
                    "current": item.get("main", {}).get("temp", 0),
                    "feels_like": item.get("main", {}).get("feels_like", 0),
                    "min": item.get("main", {}).get("temp_min", 0),
                    "max": item.get("main", {}).get("temp_max", 0)
                },
                "humidity": item.get("main", {}).get("humidity", 0),
                "pressure": item.get("main", {}).get("pressure", 0),
                "wind": {
                    "speed": item.get("wind", {}).get("speed", 0),
                    "direction": item.get("wind", {}).get("deg", 0)
                },
                "weather": {
                    "main": item.get("weather", [{}])[0].get("main", ""),
                    "description": item.get("weather", [{}])[0].get("description", ""),
                    "icon": item.get("weather", [{}])[0].get("icon", "")
                },
                "clouds": item.get("clouds", {}).get("all", 0),
                "pop": item.get("pop", 0)  # Probabilidade de precipitação
            }
            
            processed_forecasts.append(forecast)
        
        return processed_forecasts
    
    def _get_mock_current_weather(self, lat: float, lon: float, units: str) -> Dict:
        """Dados simulados de clima atual quando a API não está disponível"""
        temp_unit = "°C" if units == "metric" else "°F"
        speed_unit = "m/s" if units == "metric" else "mph"
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "location": "Localização simulada",
            "country": "BR",
            "timestamp": datetime.now().isoformat(),
            "temperature": {
                "current": 25.0,
                "feels_like": 27.0,
                "min": 20.0,
                "max": 30.0
            },
            "humidity": 65,
            "pressure": 1013,
            "wind": {
                "speed": 5.0,
                "direction": 180
            },
            "weather": {
                "main": "Clear",
                "description": "céu limpo",
                "icon": "01d"
            },
            "visibility": 10000,
            "clouds": 0,
            "units": units,
            "data_source": "OpenWeatherMap (simulated)",
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_forecast(self, lat: float, lon: float, units: str) -> Dict:
        """Dados simulados de previsão quando a API não está disponível"""
        forecast_list = []
        
        for i in range(40):  # 5 dias * 8 previsões por dia
            forecast_list.append({
                "timestamp": (datetime.now() + timedelta(hours=i*3)).isoformat(),
                "temperature": {
                    "current": 25.0 + (i * 0.5),
                    "feels_like": 27.0 + (i * 0.5),
                    "min": 20.0 + (i * 0.3),
                    "max": 30.0 + (i * 0.7)
                },
                "humidity": 65 + (i % 10),
                "pressure": 1013,
                "wind": {
                    "speed": 5.0 + (i % 3),
                    "direction": (180 + i * 10) % 360
                },
                "weather": {
                    "main": "Clear" if i % 2 == 0 else "Clouds",
                    "description": "céu limpo" if i % 2 == 0 else "nublado",
                    "icon": "01d" if i % 2 == 0 else "02d"
                },
                "clouds": 0 if i % 2 == 0 else 50,
                "pop": 0.1 if i % 3 == 0 else 0.0
            })
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "location": "Localização simulada",
            "country": "BR",
            "forecast": forecast_list,
            "units": units,
            "data_source": "OpenWeatherMap (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_air_pollution(self, lat: float, lon: float) -> Dict:
        """Dados simulados de poluição do ar quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "timestamp": datetime.now().isoformat(),
            "aqi": 2,  # Bom
            "components": {
                "co": 200.0,
                "no": 0.0,
                "no2": 10.0,
                "o3": 30.0,
                "so2": 2.0,
                "pm2_5": 10.0,
                "pm10": 20.0,
                "nh3": 0.0
            },
            "data_source": "OpenWeatherMap (simulated)",
            "note": "Dados simulados - API não disponível"
        }
