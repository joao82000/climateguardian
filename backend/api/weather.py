"""
Weather API
Endpoints para dados climáticos integrados de múltiplas fontes
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from pydantic import BaseModel
from backend.services.nasa_gpm import NASAGPMService
from backend.services.nasa_modis import NASAMODISService
from backend.services.openweathermap import OpenWeatherMapService

router = APIRouter()
nasa_gpm_service = NASAGPMService()
nasa_modis_service = NASAMODISService()
openweathermap_service = OpenWeatherMapService()

class WeatherResponse(BaseModel):
    """Modelo de resposta para dados climáticos"""
    coordinates: dict
    location: str
    timestamp: str
    current_weather: dict
    nasa_data: dict
    forecast: dict
    data_sources: List[str]

class HistoricalWeatherResponse(BaseModel):
    """Modelo de resposta para dados históricos"""
    coordinates: dict
    date_range: dict
    temperature_history: dict
    precipitation_history: dict
    data_sources: List[str]
    timestamp: str

@router.get("/weather", response_model=WeatherResponse)
async def get_weather(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    units: str = Query("metric", regex="^(metric|imperial|kelvin)$", description="Unidades de medida")
):
    """
    Obtém dados climáticos integrados para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        units: Unidades de medida (metric, imperial, kelvin)
    
    Returns:
        Dados climáticos integrados de múltiplas fontes
    """
    try:
        # Coletar dados de todas as fontes em paralelo
        current_weather_task = openweathermap_service.get_current_weather(lat, lon, units)
        forecast_task = openweathermap_service.get_forecast(lat, lon, units)
        nasa_precipitation_task = nasa_gpm_service.get_precipitation_data(lat, lon)
        nasa_temperature_task = nasa_modis_service.get_land_surface_temperature(lat, lon)
        nasa_vegetation_task = nasa_modis_service.get_vegetation_index(lat, lon)
        
        # Aguardar todas as tarefas
        current_weather, forecast, nasa_precipitation, nasa_temperature, nasa_vegetation = await asyncio.gather(
            current_weather_task,
            forecast_task,
            nasa_precipitation_task,
            nasa_temperature_task,
            nasa_vegetation_task
        )
        
        # Integrar dados da NASA
        nasa_data = {
            "precipitation": nasa_precipitation,
            "land_surface_temperature": nasa_temperature,
            "vegetation_index": nasa_vegetation,
            "water_vapor": await nasa_gpm_service.get_water_vapor_data(lat, lon)
        }
        
        # Construir resposta integrada
        weather_response = {
            "coordinates": {"lat": lat, "lon": lon},
            "location": current_weather.get("location", "Localização desconhecida"),
            "timestamp": current_weather.get("timestamp", ""),
            "current_weather": current_weather,
            "nasa_data": nasa_data,
            "forecast": forecast,
            "data_sources": [
                "OpenWeatherMap",
                "NASA GPM",
                "NASA MODIS"
            ]
        }
        
        return WeatherResponse(**weather_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados climáticos para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/weather/historical", response_model=HistoricalWeatherResponse)
async def get_historical_weather(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    days: int = Query(30, ge=1, le=365, description="Número de dias para buscar")
):
    """
    Obtém dados climáticos históricos para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        days: Número de dias para buscar (1-365)
    
    Returns:
        Dados climáticos históricos
    """
    try:
        # Coletar dados históricos
        temperature_history = await nasa_modis_service.get_historical_temperature(lat, lon, days)
        precipitation_history = await nasa_gpm_service.get_historical_precipitation(lat, lon, days)
        
        # Construir resposta
        historical_response = {
            "coordinates": {"lat": lat, "lon": lon},
            "date_range": {
                "start": temperature_history.get("date_range", {}).get("start", ""),
                "end": temperature_history.get("date_range", {}).get("end", ""),
                "days": days
            },
            "temperature_history": temperature_history,
            "precipitation_history": precipitation_history,
            "data_sources": [
                "NASA MODIS",
                "NASA GPM"
            ],
            "timestamp": temperature_history.get("timestamp", "")
        }
        
        return HistoricalWeatherResponse(**historical_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados históricos para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/weather/forecast")
async def get_weather_forecast(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    units: str = Query("metric", regex="^(metric|imperial|kelvin)$", description="Unidades de medida")
):
    """
    Obtém previsão do tempo detalhada
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        units: Unidades de medida (metric, imperial, kelvin)
    
    Returns:
        Previsão do tempo detalhada
    """
    try:
        # Obter previsões de múltiplas fontes
        openweather_forecast = await openweathermap_service.get_forecast(lat, lon, units)
        nasa_precipitation_forecast = await nasa_gpm_service.get_precipitation_forecast(lat, lon)
        
        # Integrar previsões
        integrated_forecast = {
            "coordinates": {"lat": lat, "lon": lon},
            "openweathermap_forecast": openweather_forecast,
            "nasa_precipitation_forecast": nasa_precipitation_forecast,
            "units": units,
            "data_sources": [
                "OpenWeatherMap",
                "NASA GPM"
            ],
            "timestamp": datetime.now().isoformat(),
            "note": "Previsões integradas de múltiplas fontes"
        }
        
        return integrated_forecast
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter previsão para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/weather/air-quality")
async def get_air_quality(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude")
):
    """
    Obtém dados de qualidade do ar
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
    
    Returns:
        Dados de qualidade do ar
    """
    try:
        air_pollution = await openweathermap_service.get_air_pollution(lat, lon)
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "air_quality": air_pollution,
            "data_source": "OpenWeatherMap",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados de qualidade do ar para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/weather/satellite")
async def get_satellite_data(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    layer: str = Query("true_color", regex="^(true_color|vegetation|temperature)$", description="Tipo de camada")
):
    """
    Obtém dados de satélite para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        layer: Tipo de camada (true_color, vegetation, temperature)
    
    Returns:
        Dados de satélite
    """
    try:
        satellite_data = await nasa_modis_service.get_satellite_imagery(lat, lon, layer=layer)
        
        return satellite_data
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados de satélite para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/weather/summary")
async def get_weather_summary(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    units: str = Query("metric", regex="^(metric|imperial|kelvin)$", description="Unidades de medida")
):
    """
    Obtém resumo climático para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        units: Unidades de medida (metric, imperial, kelvin)
    
    Returns:
        Resumo climático integrado
    """
    try:
        # Obter dados básicos
        current_weather = await openweathermap_service.get_current_weather(lat, lon, units)
        nasa_temperature = await nasa_modis_service.get_land_surface_temperature(lat, lon)
        nasa_vegetation = await nasa_modis_service.get_vegetation_index(lat, lon)
        
        # Construir resumo
        summary = {
            "coordinates": {"lat": lat, "lon": lon},
            "location": current_weather.get("location", "Localização desconhecida"),
            "current_conditions": {
                "temperature": current_weather.get("temperature", {}),
                "weather": current_weather.get("weather", {}),
                "humidity": current_weather.get("humidity", 0),
                "wind": current_weather.get("wind", {})
            },
            "nasa_insights": {
                "land_surface_temperature": nasa_temperature.get("land_surface_temperature_c", 0),
                "vegetation_health": nasa_vegetation.get("vegetation_health", "unknown"),
                "ndvi": nasa_vegetation.get("ndvi", 0)
            },
            "units": units,
            "data_sources": [
                "OpenWeatherMap",
                "NASA MODIS"
            ],
            "timestamp": datetime.now().isoformat()
        }
        
        return summary
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter resumo climático para coordenadas ({lat}, {lon}): {str(e)}"
        )

# Importar módulos necessários
import asyncio
from datetime import datetime
