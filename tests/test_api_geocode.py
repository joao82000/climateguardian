"""
Testes para a API de Geocodificação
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
async def test_geocode_success(client):
    """Testa geocodificação bem-sucedida"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "osm_id": "456",
                    "osm_type": "node",
                    "display_name": "São Paulo, SP, Brasil",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "boundingbox": ["-23.5505", "-23.5505", "-46.6333", "-46.6333"],
                    "address": {"city": "São Paulo", "country": "Brasil", "country_code": "br"},
                    "extratags": {},
                    "namedetails": {},
                    "importance": 0.8,
                    "type": "city",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/geocode?city=São Paulo&limit=5")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["query"] == "São Paulo"
        assert data["results_count"] == 1
        assert len(data["results"]) == 1
        assert data["results"][0]["coordinates"]["lat"] == -23.5505
        assert data["results"][0]["coordinates"]["lon"] == -46.6333

@pytest.mark.asyncio
async def test_geocode_with_country_filter(client):
    """Testa geocodificação com filtro de país"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "display_name": "São Paulo, SP, Brasil",
                    "address": {"city": "São Paulo", "country": "Brasil"},
                    "importance": 0.8,
                    "type": "city",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/geocode?city=São Paulo&countrycodes=br")
        
        assert response.status_code == 200
        data = response.json()
        assert data["results_count"] == 1

@pytest.mark.asyncio
async def test_geocode_limit_validation(client):
    """Testa validação do parâmetro limit"""
    # Testar limite mínimo
    response = await client.get("/api/geocode?city=São Paulo&limit=0")
    assert response.status_code == 422
    
    # Testar limite máximo
    response = await client.get("/api/geocode?city=São Paulo&limit=25")
    assert response.status_code == 422
    
    # Testar valor válido
    response = await client.get("/api/geocode?city=São Paulo&limit=10")
    assert response.status_code == 200

@pytest.mark.asyncio
async def test_geocode_missing_city(client):
    """Testa parâmetro city obrigatório"""
    response = await client.get("/api/geocode")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_reverse_geocode_success(client):
    """Testa geocodificação reversa bem-sucedida"""
    with patch('backend.api.geocode.nominatim_service.reverse_geocode') as mock_reverse:
        mock_reverse.return_value = {
            "coordinates": {"lat": -23.5505, "lon": -46.6333},
            "zoom": 18,
            "result": {
                "place_id": "123",
                "osm_id": "456",
                "osm_type": "node",
                "display_name": "São Paulo, SP, Brasil",
                "address": {"city": "São Paulo", "country": "Brasil"},
                "extratags": {},
                "namedetails": {},
                "type": "city",
                "class": "place"
            },
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/reverse-geocode?lat=-23.5505&lon=-46.6333&zoom=18")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["coordinates"]["lat"] == -23.5505
        assert data["coordinates"]["lon"] == -46.6333
        assert data["zoom"] == 18
        assert "result" in data

@pytest.mark.asyncio
async def test_reverse_geocode_coordinate_validation(client):
    """Testa validação de coordenadas na geocodificação reversa"""
    # Latitude inválida
    response = await client.get("/api/reverse-geocode?lat=100&lon=-46.6333")
    assert response.status_code == 422
    
    # Longitude inválida
    response = await client.get("/api/reverse-geocode?lat=-23.5505&lon=200")
    assert response.status_code == 422
    
    # Zoom inválido
    response = await client.get("/api/reverse-geocode?lat=-23.5505&lon=-46.6333&zoom=25")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_reverse_geocode_missing_parameters(client):
    """Testa parâmetros obrigatórios na geocodificação reversa"""
    response = await client.get("/api/reverse-geocode")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_search_nearby_success(client):
    """Testa busca de locais próximos bem-sucedida"""
    with patch('backend.api.geocode.nominatim_service.search_nearby') as mock_nearby:
        mock_nearby.return_value = {
            "coordinates": {"lat": -23.5505, "lon": -46.6333},
            "radius_meters": 1000,
            "results_count": 2,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5506, "lon": -46.6334},
                    "display_name": "Local próximo 1",
                    "type": "place",
                    "class": "place"
                },
                {
                    "place_id": "124",
                    "coordinates": {"lat": -23.5504, "lon": -46.6332},
                    "display_name": "Local próximo 2",
                    "type": "place",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/nearby?lat=-23.5505&lon=-46.6333&radius=1000&limit=10")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["coordinates"]["lat"] == -23.5505
        assert data["coordinates"]["lon"] == -46.6333
        assert data["radius_meters"] == 1000
        assert data["results_count"] == 2
        assert len(data["results"]) == 2

@pytest.mark.asyncio
async def test_search_nearby_parameter_validation(client):
    """Testa validação de parâmetros na busca de locais próximos"""
    # Raio inválido
    response = await client.get("/api/nearby?lat=-23.5505&lon=-46.6333&radius=50&limit=10")
    assert response.status_code == 422
    
    response = await client.get("/api/nearby?lat=-23.5505&lon=-46.6333&radius=60000&limit=10")
    assert response.status_code == 422
    
    # Limite inválido
    response = await client.get("/api/nearby?lat=-23.5505&lon=-46.6333&radius=1000&limit=0")
    assert response.status_code == 422
    
    response = await client.get("/api/nearby?lat=-23.5505&lon=-46.6333&radius=1000&limit=60")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_get_city_coordinates_success(client):
    """Testa obtenção de coordenadas de cidade bem-sucedida"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "display_name": "São Paulo, SP, Brasil",
                    "address": {"city": "São Paulo", "country": "Brasil", "country_code": "br"}
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/coordinates/São Paulo")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["city"] == "São Paulo"
        assert data["coordinates"]["lat"] == -23.5505
        assert data["coordinates"]["lon"] == -46.6333
        assert data["country"] == "Brasil"

@pytest.mark.asyncio
async def test_get_city_coordinates_not_found(client):
    """Testa cidade não encontrada"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "CidadeInexistente",
            "results_count": 0,
            "results": [],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/coordinates/CidadeInexistente")
        
        assert response.status_code == 404
        data = response.json()
        assert "Cidade 'CidadeInexistente' não encontrada" in data["detail"]

@pytest.mark.asyncio
async def test_get_city_coordinates_with_country_filter(client):
    """Testa obtenção de coordenadas com filtro de país"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "display_name": "São Paulo, SP, Brasil",
                    "address": {"city": "São Paulo", "country": "Brasil", "country_code": "br"}
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/coordinates/São Paulo?country=br")
        
        assert response.status_code == 200
        data = response.json()
        assert data["city"] == "São Paulo"

@pytest.mark.asyncio
async def test_service_error_handling(client):
    """Testa tratamento de erros dos serviços"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.side_effect = Exception("Erro interno do serviço")
        
        response = await client.get("/api/geocode?city=São Paulo")
        
        assert response.status_code == 500
        data = response.json()
        assert "detail" in data
        assert "Erro ao geocodificar cidade 'São Paulo'" in data["detail"]

@pytest.mark.asyncio
async def test_coordinate_boundaries(client):
    """Testa limites das coordenadas geográficas"""
    # Testar coordenadas nos limites
    response = await client.get("/api/reverse-geocode?lat=90&lon=180&zoom=18")
    assert response.status_code == 200
    
    response = await client.get("/api/reverse-geocode?lat=-90&lon=-180&zoom=18")
    assert response.status_code == 200
    
    # Testar coordenadas fora dos limites
    response = await client.get("/api/reverse-geocode?lat=91&lon=0&zoom=18")
    assert response.status_code == 422
    
    response = await client.get("/api/reverse-geocode?lat=0&lon=181&zoom=18")
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_zoom_levels(client):
    """Testa diferentes níveis de zoom"""
    zoom_levels = [0, 5, 10, 15, 18]
    
    with patch('backend.api.geocode.nominatim_service.reverse_geocode') as mock_reverse:
        mock_reverse.return_value = {
            "coordinates": {"lat": -23.5505, "lon": -46.6333},
            "zoom": 18,
            "result": {
                "place_id": "123",
                "display_name": "São Paulo, SP, Brasil",
                "address": {"city": "São Paulo", "country": "Brasil"},
                "type": "city",
                "class": "place"
            },
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        for zoom in zoom_levels:
            response = await client.get(f"/api/reverse-geocode?lat=-23.5505&lon=-46.6333&zoom={zoom}")
            assert response.status_code == 200

@pytest.mark.asyncio
async def test_country_codes_format(client):
    """Testa formato dos códigos de país"""
    country_codes = ["br", "us", "ca", "mx"]
    
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "display_name": "São Paulo, SP, Brasil",
                    "address": {"city": "São Paulo", "country": "Brasil"},
                    "importance": 0.8,
                    "type": "city",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        for country in country_codes:
            response = await client.get(f"/api/geocode?city=São Paulo&countrycodes={country}")
            assert response.status_code == 200

@pytest.mark.asyncio
async def test_multiple_country_codes(client):
    """Testa múltiplos códigos de país"""
    with patch('backend.api.geocode.nominatim_service.geocode') as mock_geocode:
        mock_geocode.return_value = {
            "query": "São Paulo",
            "results_count": 1,
            "results": [
                {
                    "place_id": "123",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "display_name": "São Paulo, SP, Brasil",
                    "address": {"city": "São Paulo", "country": "Brasil"},
                    "importance": 0.8,
                    "type": "city",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap)",
            "timestamp": "2024-01-01T12:00:00"
        }
        
        response = await client.get("/api/geocode?city=São Paulo&countrycodes=br,us,ca")
        assert response.status_code == 200
