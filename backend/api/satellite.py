"""
Satellite API
Endpoints para dados e imagens de satélite da NASA
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from pydantic import BaseModel
from backend.services.nasa_modis import NASAMODISService
from datetime import datetime, timedelta

router = APIRouter()
nasa_modis_service = NASAMODISService()

class SatelliteImageryResponse(BaseModel):
    """Modelo de resposta para imagens de satélite"""
    coordinates: dict
    date: str
    layer: str
    images: List[str]
    data_source: str
    timestamp: str

class SatelliteDataResponse(BaseModel):
    """Modelo de resposta para dados de satélite"""
    coordinates: dict
    date: str
    temperature_data: dict
    vegetation_data: dict
    data_source: str
    timestamp: str

@router.get("/satellite", response_model=SatelliteImageryResponse)
async def get_satellite_imagery(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    layer: str = Query("true_color", regex="^(true_color|vegetation|temperature)$", description="Tipo de camada"),
    date: Optional[str] = Query(None, description="Data específica (YYYY-MM-DD) ou hoje se não fornecida")
):
    """
    Obtém imagens de satélite para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        layer: Tipo de camada (true_color, vegetation, temperature)
        date: Data específica ou hoje se não fornecida
    
    Returns:
        URLs de imagens de satélite
    """
    try:
        # Validar e processar data
        if date:
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Formato de data inválido. Use YYYY-MM-DD"
                )
        
        # Obter imagens de satélite
        satellite_data = await nasa_modis_service.get_satellite_imagery(
            lat=lat,
            lon=lon,
            date=date,
            layer=layer
        )
        
        return SatelliteImageryResponse(**satellite_data)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter imagens de satélite para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/satellite/data", response_model=SatelliteDataResponse)
async def get_satellite_data(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    date: Optional[str] = Query(None, description="Data específica (YYYY-MM-DD) ou hoje se não fornecida")
):
    """
    Obtém dados de satélite integrados para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        date: Data específica ou hoje se não fornecida
    
    Returns:
        Dados integrados de satélite
    """
    try:
        # Validar e processar data
        if date:
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Formato de data inválido. Use YYYY-MM-DD"
                )
        
        # Obter dados de múltiplas fontes
        temperature_data = await nasa_modis_service.get_land_surface_temperature(lat, lon, date)
        vegetation_data = await nasa_modis_service.get_vegetation_index(lat, lon, date)
        
        # Construir resposta integrada
        satellite_data_response = {
            "coordinates": {"lat": lat, "lon": lon},
            "date": date or datetime.now().strftime("%Y-%m-%d"),
            "temperature_data": temperature_data,
            "vegetation_data": vegetation_data,
            "data_source": "NASA MODIS",
            "timestamp": datetime.now().isoformat()
        }
        
        return SatelliteDataResponse(**satellite_data_response)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados de satélite para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/satellite/temperature")
async def get_satellite_temperature(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    date: Optional[str] = Query(None, description="Data específica (YYYY-MM-DD) ou hoje se não fornecida")
):
    """
    Obtém dados de temperatura da superfície terrestre via satélite
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        date: Data específica ou hoje se não fornecida
    
    Returns:
        Dados de temperatura da superfície terrestre
    """
    try:
        # Validar e processar data
        if date:
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Formato de data inválido. Use YYYY-MM-DD"
                )
        
        # Obter dados de temperatura
        temperature_data = await nasa_modis_service.get_land_surface_temperature(lat, lon, date)
        
        return temperature_data
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados de temperatura para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/satellite/vegetation")
async def get_satellite_vegetation(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    date: Optional[str] = Query(None, description="Data específica (YYYY-MM-DD) ou hoje se não fornecida")
):
    """
    Obtém dados de vegetação via satélite (NDVI)
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        date: Data específica ou hoje se não fornecida
    
    Returns:
        Dados de vegetação (NDVI)
    """
    try:
        # Validar e processar data
        if date:
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Formato de data inválido. Use YYYY-MM-DD"
                )
        
        # Obter dados de vegetação
        vegetation_data = await nasa_modis_service.get_vegetation_index(lat, lon, date)
        
        return vegetation_data
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados de vegetação para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/satellite/historical")
async def get_satellite_historical_data(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    days: int = Query(30, ge=1, le=365, description="Número de dias para buscar"),
    data_type: str = Query("temperature", regex="^(temperature|vegetation|both)$", description="Tipo de dados")
):
    """
    Obtém dados históricos de satélite para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        days: Número de dias para buscar (1-365)
        data_type: Tipo de dados (temperature, vegetation, both)
    
    Returns:
        Dados históricos de satélite
    """
    try:
        historical_data = {}
        
        if data_type in ["temperature", "both"]:
            temperature_history = await nasa_modis_service.get_historical_temperature(lat, lon, days)
            historical_data["temperature"] = temperature_history
        
        if data_type in ["vegetation", "both"]:
            # Para vegetação, vamos simular dados históricos baseados na data atual
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days)
            
            vegetation_history = {
                "coordinates": {"lat": lat, "lon": lon},
                "date_range": {
                    "start": start_date.strftime("%Y-%m-%d"),
                    "end": end_date.strftime("%Y-%m-%d")
                },
                "data": [],
                "data_source": "NASA MODIS (simulated)",
                "timestamp": datetime.now().isoformat()
            }
            
            current_date = start_date
            while current_date <= end_date:
                date_str = current_date.strftime("%Y-%m-%d")
                vegetation_data = await nasa_modis_service.get_vegetation_index(lat, lon, date_str)
                
                vegetation_history["data"].append({
                    "date": date_str,
                    "ndvi": vegetation_data.get("ndvi", 0),
                    "vegetation_health": vegetation_data.get("vegetation_health", "unknown")
                })
                
                current_date += timedelta(days=1)
            
            historical_data["vegetation"] = vegetation_history
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date_range": {
                "start": (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d"),
                "end": datetime.now().strftime("%Y-%m-%d"),
                "days": days
            },
            "data_type": data_type,
            "historical_data": historical_data,
            "data_source": "NASA MODIS",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter dados históricos para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/satellite/layers")
async def get_available_layers():
    """
    Retorna as camadas de satélite disponíveis
    
    Returns:
        Lista de camadas disponíveis
    """
    return {
        "available_layers": [
            {
                "id": "true_color",
                "name": "True Color",
                "description": "Imagem em cores naturais",
                "best_for": "Visualização geral da área"
            },
            {
                "id": "vegetation",
                "name": "Vegetation Index",
                "description": "Índice de vegetação (NDVI)",
                "best_for": "Análise de saúde da vegetação"
            },
            {
                "id": "temperature",
                "name": "Land Surface Temperature",
                "description": "Temperatura da superfície terrestre",
                "best_for": "Análise de temperatura do solo"
            }
        ],
        "data_source": "NASA MODIS",
        "timestamp": datetime.now().isoformat()
    }
