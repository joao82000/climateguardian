"""
Testes para a API de Clima
"""

import pytest
import asyncio
from httpx import AsyncClient
from backend.main import app
from unittest.mock import patch, AsyncMock

@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_get_weather_success(client):
    """Testa obtenção bem-sucedida de dados climáticos"""
    with patch('backend.api.weather.asyncio.gather') as mock_gather:
        # Mock dos dados retornados pelos serviços
        mock_gather.return_value = [
            {
                "location": "São Paulo",
                "temperature": {"current": 25.0, "feels_like": 27.0, "min": 20.0, "max": 30.0},
                "humidity": 65,
                "pressure": 1013,
                "wind": {"speed": 5.0, "direction": 180},
                "weather": {"main": "Clear", "description": "céu limpo", "icon": "01d"},
                "timestamp": "2024-01-01T12:00:00"
            },
            {
                "forecast": [],
                "timestamp": "2024-01-01T12:00:00"
            },
            {
                "data": [],
                "timestamp": "2024-01-01T12:00:00"
            },
            {
                "land_surface_temperature_c": 26.85,
                "timestamp": "2024-01-01T12:00:00"
            },
            {
                "ndvi": 0.6,
                "vegetation_health": "good",
                "timestamp": "2024-01-01T12:00:00"
            }
        ]
        
        response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=metric")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "location" in data
        assert "current_weather" in data
        assert "nasa_data" in data
        assert "forecast" in data
        assert "data_sources" in data

@pytest.mark.asyncio
async def test_get_weather_invalid_coordinates(client):
    """Testa validação de coordenadas inválidas"""
    # Latitude inválida
    response = await client.get("/api/weather?lat=100&lon=-46.6333&units=metric")
    assert response.status_code == 422
    
    # Longitude inválida
    response = await client.get("/api/weather?lat=-23.5505&lon=200&units=metric")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_get_weather_invalid_units(client):
    """Testa validação de unidades inválidas"""
    response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=invalid")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_get_weather_missing_parameters(client):
    """Testa parâmetros obrigatórios ausentes"""
    response = await client.get("/api/weather")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_get_historical_weather_success(client):
    """Testa obtenção bem-sucedida de dados históricos"""
    with patch('backend.api.weather.NASAMODISService.get_historical_temperature') as mock_temp, \
         patch('backend.api.weather.NASAGPMService.get_historical_precipitation') as mock_precip:
        
        mock_temp.return_value = {
            "date_range": {"start": "2024-01-01", "end": "2024-01-07"},
            "data": [],
            "timestamp": "2024-01-01T12:00:00"
        }
        
        mock_precip.return_value = {
            "date_range": {"start": "2024-01-01", "end": "2024-01-07"},
            "data": [],
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/weather/historical?lat=-23.5505&lon=-46.6333&days=7")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "date_range" in data
        assert "temperature_history" in data
        assert "precipitation_history" in data

@pytest.mark.asyncio
async def test_get_weather_forecast_success(client):
    """Testa obtenção bem-sucedida de previsão do tempo"""
    with patch('backend.api.weather.OpenWeatherMapService.get_forecast') as mock_forecast, \
         patch('backend.api.weather.NASAGPMService.get_precipitation_forecast') as mock_nasa_forecast:
        
        mock_forecast.return_value = {
            "forecast": [],
            "timestamp": "2024-01-01T12:00:00"
        }
        
        mock_nasa_forecast.return_value = {
            "data": [],
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/weather/forecast?lat=-23.5505&lon=-46.6333&units=metric")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "openweathermap_forecast" in data
        assert "nasa_precipitation_forecast" in data

@pytest.mark.asyncio
async def test_get_air_quality_success(client):
    """Testa obtenção bem-sucedida de dados de qualidade do ar"""
    with patch('backend.api.weather.OpenWeatherMapService.get_air_pollution') as mock_air:
        mock_air.return_value = {
            "aqi": 2,
            "components": {},
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/weather/air-quality?lat=-23.5505&lon=-46.6333")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "air_quality" in data

@pytest.mark.asyncio
async def test_get_satellite_data_success(client):
    """Testa obtenção bem-sucedida de dados de satélite"""
    with patch('backend.api.weather.NASAMODISService.get_satellite_imagery') as mock_satellite:
        mock_satellite.return_value = {
            "coordinates": {"lat": -23.5505, "lon": -46.6333},
            "date": "2024-01-01",
            "layer": "true_color",
            "images": [],
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/weather/satellite?lat=-23.5505&lon=-46.6333&layer=true_color")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "layer" in data
        assert "images" in data

@pytest.mark.asyncio
async def test_get_weather_summary_success(client):
    """Testa obtenção bem-sucedida de resumo climático"""
    with patch('backend.api.weather.OpenWeatherMapService.get_current_weather') as mock_weather, \
         patch('backend.api.weather.NASAMODISService.get_land_surface_temperature') as mock_temp, \
         patch('backend.api.weather.NASAMODISService.get_vegetation_index') as mock_veg:
        
        mock_weather.return_value = {
            "location": "São Paulo",
            "temperature": {"current": 25.0},
            "weather": {"description": "céu limpo"},
            "humidity": 65,
            "wind": {"speed": 5.0},
            "timestamp": "2024-01-01T12:00:00"
        }
        
        mock_temp.return_value = {
            "land_surface_temperature_c": 26.85,
            "timestamp": "2024-01-01T12:00:00"
        }
        
        mock_veg.return_value = {
            "ndvi": 0.6,
            "vegetation_health": "good",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/weather/summary?lat=-23.5505&lon=-46.6333&units=metric")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "coordinates" in data
        assert "current_conditions" in data
        assert "nasa_insights" in data

@pytest.mark.asyncio
async def test_service_error_handling(client):
    """Testa tratamento de erros dos serviços"""
    with patch('backend.api.weather.asyncio.gather') as mock_gather:
        mock_gather.side_effect = Exception("Erro interno do serviço")
        
        response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=metric")
        
        assert response.status_code == 500
        data = response.json()
        assert "detail" in data
        assert "Erro ao obter dados climáticos" in data["detail"]

@pytest.mark.asyncio
async def test_units_conversion(client):
    """Testa conversão de unidades"""
    with patch('backend.api.weather.asyncio.gather') as mock_gather:
        mock_gather.return_value = [
            {
                "location": "São Paulo",
                "temperature": {"current": 25.0, "feels_like": 27.0, "min": 20.0, "max": 30.0},
                "humidity": 65,
                "pressure": 1013,
                "wind": {"speed": 5.0, "direction": 180},
                "weather": {"main": "Clear", "description": "céu limpo", "icon": "01d"},
                "timestamp": "2024-01-01T12:00:00"
            },
            {"forecast": [], "timestamp": "2024-01-01T12:00:00"},
            {"data": [], "timestamp": "2024-01-01T12:00:00"},
            {"land_surface_temperature_c": 26.85, "timestamp": "2024-01-01T12:00:00"},
            {"ndvi": 0.6, "vegetation_health": "good", "timestamp": "2024-01-01T12:00:00"}
        ]
        
        # Testar unidades métricas
        response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=metric")
        assert response.status_code == 200
        
        # Testar unidades imperiais
        response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=imperial")
        assert response.status_code == 200
        
        # Testar unidades Kelvin
        response = await client.get("/api/weather?lat=-23.5505&lon=-46.6333&units=kelvin")
        assert response.status_code == 200

@pytest.mark.asyncio
async def test_coordinate_boundaries(client):
    """Testa limites das coordenadas geográficas"""
    # Testar coordenadas nos limites
    response = await client.get("/api/weather?lat=90&lon=180&units=metric")
    assert response.status_code == 200
    
    response = await client.get("/api/weather?lat=-90&lon=-180&units=metric")
    assert response.status_code == 200
    
    # Testar coordenadas fora dos limites
    response = await client.get("/api/weather?lat=91&lon=0&units=metric")
    assert response.status_code == 422
    
    response = await client.get("/api/weather?lat=0&lon=181&units=metric")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_historical_days_limits(client):
    """Testa limites do parâmetro days para dados históricos"""
    # Testar limite mínimo
    response = await client.get("/api/weather/historical?lat=-23.5505&lon=-46.6333&days=1")
    assert response.status_code == 200
    
    # Testar limite máximo
    response = await client.get("/api/weather/historical?lat=-23.5505&lon=-46.6333&days=365")
    assert response.status_code == 200
    
    # Testar valor abaixo do limite
    response = await client.get("/api/weather/historical?lat=-23.5505&lon=-46.6333&days=0")
    assert response.status_code == 422
    
    # Testar valor acima do limite
    response = await client.get("/api/weather/historical?lat=-23.5505&lon=-46.6333&days=366")
    assert response.status_code == 422
