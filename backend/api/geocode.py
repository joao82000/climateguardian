"""
Geocoding API
Endpoints para geocodificação e geocodificação reversa
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from pydantic import BaseModel
from backend.services.nominatim import NominatimService

router = APIRouter()
nominatim_service = NominatimService()

class GeocodingResponse(BaseModel):
    """Modelo de resposta para geocodificação"""
    query: str
    results_count: int
    results: List[dict]
    data_source: str
    timestamp: str

class ReverseGeocodingResponse(BaseModel):
    """Modelo de resposta para geocodificação reversa"""
    coordinates: dict
    zoom: int
    result: dict
    data_source: str
    timestamp: str

class NearbySearchResponse(BaseModel):
    """Modelo de resposta para busca de locais próximos"""
    coordinates: dict
    radius_meters: float
    results_count: int
    results: List[dict]
    data_source: str
    timestamp: str

@router.get("/geocode", response_model=GeocodingResponse)
async def geocode(
    city: str = Query(..., description="Nome da cidade ou endereço para geocodificar"),
    limit: int = Query(5, ge=1, le=20, description="Número máximo de resultados"),
    countrycodes: Optional[str] = Query(None, description="Códigos de país separados por vírgula (ex: br,us)")
):
    """
    Converte nome de cidade ou endereço em coordenadas geográficas
    
    Args:
        city: Nome da cidade ou endereço
        limit: Número máximo de resultados (1-20)
        countrycodes: Códigos de país para filtrar resultados
    
    Returns:
        Coordenadas geográficas e informações do local
    """
    try:
        # Verificar cache primeiro
        from backend.main import get_cached_data, set_cached_data
        cache_key = f"geocode_{city.lower()}_{limit}_{countrycodes or 'all'}"
        cached_result = get_cached_data(cache_key)
        
        if cached_result:
            print(f"📦 Cache hit para: {city}")
            return GeocodingResponse(**cached_result)
        
        # Processar códigos de país se fornecidos
        country_codes_list = None
        if countrycodes:
            country_codes_list = [code.strip().lower() for code in countrycodes.split(",")]
        
        # Chamar serviço de geocodificação
        result = await nominatim_service.geocode(
            query=city,
            limit=limit,
            countrycodes=country_codes_list
        )
        
        # Salvar no cache
        set_cached_data(cache_key, result)
        
        return GeocodingResponse(**result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao geocodificar cidade '{city}': {str(e)}"
        )

@router.get("/reverse-geocode", response_model=ReverseGeocodingResponse)
async def reverse_geocode(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    zoom: int = Query(18, ge=0, le=18, description="Nível de zoom para detalhamento")
):
    """
    Converte coordenadas geográficas em endereço
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        zoom: Nível de zoom (0-18)
    
    Returns:
        Endereço e informações do local
    """
    try:
        # Chamar serviço de geocodificação reversa
        result = await nominatim_service.reverse_geocode(
            lat=lat,
            lon=lon,
            zoom=zoom
        )
        
        return ReverseGeocodingResponse(**result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao fazer geocodificação reversa para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/nearby", response_model=NearbySearchResponse)
async def search_nearby(
    lat: float = Query(..., ge=-90, le=90, description="Latitude central"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude central"),
    radius: float = Query(1000, ge=100, le=50000, description="Raio de busca em metros"),
    limit: int = Query(10, ge=1, le=50, description="Número máximo de resultados")
):
    """
    Busca locais próximos a coordenadas específicas
    
    Args:
        lat: Latitude central
        lon: Longitude central
        radius: Raio de busca em metros (100-50000)
        limit: Número máximo de resultados (1-50)
    
    Returns:
        Lista de locais próximos
    """
    try:
        # Chamar serviço de busca próxima
        result = await nominatim_service.search_nearby(
            lat=lat,
            lon=lon,
            radius=radius,
            limit=limit
        )
        
        return NearbySearchResponse(**result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao buscar locais próximos às coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/coordinates/{city}")
async def get_city_coordinates(
    city: str,
    country: Optional[str] = Query(None, description="Código do país (ex: br)")
):
    """
    Endpoint simplificado para obter coordenadas de uma cidade
    
    Args:
        city: Nome da cidade
        country: Código do país (opcional)
    
    Returns:
        Coordenadas da cidade
    """
    try:
        # Configurar códigos de país se fornecidos
        country_codes = [country] if country else None
        
        # Buscar coordenadas
        result = await nominatim_service.geocode(
            query=city,
            limit=1,
            countrycodes=country_codes
        )
        
        if result["results_count"] == 0:
            raise HTTPException(
                status_code=404,
                detail=f"Cidade '{city}' não encontrada"
            )
        
        # Retornar primeiro resultado
        first_result = result["results"][0]
        
        return {
            "city": city,
            "coordinates": first_result["coordinates"],
            "display_name": first_result["display_name"],
            "country": first_result["address"].get("country", ""),
            "data_source": result["data_source"],
            "timestamp": result["timestamp"]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter coordenadas da cidade '{city}': {str(e)}"
        )
