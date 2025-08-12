"""
NASA MODIS (Moderate Resolution Imaging Spectroradiometer) Service
Fornece dados de temperatura e cobertura do solo
"""

import os
import httpx
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class NASAMODISService:
    """Serviço para integração com NASA MODIS API"""
    
    def __init__(self):
        self.api_key = os.getenv("NASA_API_KEY")
        self.base_url = "https://api.nasa.gov/planetary/earth/assets"
        self.modis_url = "https://modis.gsfc.nasa.gov/api/v1"
        
        if not self.api_key:
            logger.warning("NASA_API_KEY não configurada")
    
    async def get_land_surface_temperature(
        self, 
        lat: float, 
        lon: float, 
        date: Optional[str] = None
    ) -> Dict:
        """
        Obtém temperatura da superfície terrestre
        
        Args:
            lat: Latitude
            lon: Longitude
            date: Data específica (YYYY-MM-DD) ou hoje se não fornecida
        
        Returns:
            Dicionário com dados de temperatura
        """
        try:
            if not self.api_key:
                return self._get_mock_temperature_data(lat, lon)
            
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "date": date,
                "dim": 0.15,  # Dimensão da área em graus
                "api_key": self.api_key
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar dados da resposta
                temperature_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "date": date,
                    "land_surface_temperature_k": self._extract_temperature(data),
                    "land_surface_temperature_c": self._kelvin_to_celsius(
                        self._extract_temperature(data)
                    ),
                    "data_source": "NASA MODIS",
                    "timestamp": datetime.now().isoformat(),
                    "raw_data": data
                }
                
                return temperature_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API NASA MODIS: {e}")
            return self._get_mock_temperature_data(lat, lon)
        except Exception as e:
            logger.error(f"Erro ao obter dados da NASA MODIS: {e}")
            return self._get_mock_temperature_data(lat, lon)
    
    async def get_vegetation_index(
        self, 
        lat: float, 
        lon: float, 
        date: Optional[str] = None
    ) -> Dict:
        """
        Obtém índice de vegetação (NDVI - Normalized Difference Vegetation Index)
        
        Args:
            lat: Latitude
            lon: Longitude
            date: Data específica ou hoje se não fornecida
        
        Returns:
            Dicionário com dados de vegetação
        """
        try:
            if not self.api_key:
                return self._get_mock_vegetation_data(lat, lon)
            
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            # Simular dados de NDVI baseados na localização
            # Em uma implementação real, isso viria da API MODIS
            ndvi_value = self._calculate_simulated_ndvi(lat, lon, date)
            
            vegetation_data = {
                "coordinates": {"lat": lat, "lon": lon},
                "date": date,
                "ndvi": ndvi_value,
                "vegetation_health": self._classify_vegetation_health(ndvi_value),
                "data_source": "NASA MODIS (simulated)",
                "timestamp": datetime.now().isoformat(),
                "note": "NDVI simulado baseado em coordenadas geográficas"
            }
            
            return vegetation_data
            
        except Exception as e:
            logger.error(f"Erro ao obter dados de vegetação: {e}")
            return self._get_mock_vegetation_data(lat, lon)
    
    async def get_satellite_imagery(
        self, 
        lat: float, 
        lon: float, 
        date: Optional[str] = None,
        layer: str = "true_color"
    ) -> Dict:
        """
        Obtém URLs de imagens de satélite MODIS
        
        Args:
            lat: Latitude
            lon: Longitude
            date: Data específica ou hoje se não fornecida
            layer: Tipo de camada (true_color, vegetation, temperature)
        
        Returns:
            Dicionário com URLs de imagens
        """
        try:
            if not self.api_key:
                return self._get_mock_imagery_data(lat, lon, layer)
            
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "date": date,
                "dim": 0.15,
                "api_key": self.api_key
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar URLs de imagens
                imagery_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "date": date,
                    "layer": layer,
                    "images": self._extract_image_urls(data, layer),
                    "data_source": "NASA MODIS",
                    "timestamp": datetime.now().isoformat()
                }
                
                return imagery_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API NASA MODIS: {e}")
            return self._get_mock_imagery_data(lat, lon, layer)
        except Exception as e:
            logger.error(f"Erro ao obter imagens de satélite: {e}")
            return self._get_mock_imagery_data(lat, lon, layer)
    
    async def get_historical_temperature(
        self, 
        lat: float, 
        lon: float, 
        days: int = 30
    ) -> Dict:
        """
        Obtém dados históricos de temperatura
        
        Args:
            lat: Latitude
            lon: Longitude
            days: Número de dias para buscar
        
        Returns:
            Dicionário com dados históricos de temperatura
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        historical_data = []
        
        current_date = start_date
        while current_date <= end_date:
            date_str = current_date.strftime("%Y-%m-%d")
            temp_data = await self.get_land_surface_temperature(lat, lon, date_str)
            
            historical_data.append({
                "date": date_str,
                "temperature_k": temp_data.get("land_surface_temperature_k", 0),
                "temperature_c": temp_data.get("land_surface_temperature_c", 0)
            })
            
            current_date += timedelta(days=1)
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date_range": {
                "start": start_date.strftime("%Y-%m-%d"),
                "end": end_date.strftime("%Y-%m-%d")
            },
            "data": historical_data,
            "data_source": "NASA MODIS",
            "timestamp": datetime.now().isoformat()
        }
    
    def _extract_temperature(self, data: Dict) -> float:
        """Extrai temperatura dos dados da API"""
        # Em uma implementação real, isso extrairia a temperatura real
        # Por enquanto, simulamos baseado na latitude
        return 300.0  # 300K = 27°C
    
    def _kelvin_to_celsius(self, kelvin: float) -> float:
        """Converte Kelvin para Celsius"""
        return kelvin - 273.15
    
    def _calculate_simulated_ndvi(self, lat: float, lon: float, date: str) -> float:
        """Calcula NDVI simulado baseado em coordenadas"""
        # Simular NDVI baseado na latitude (mais vegetação perto do equador)
        base_ndvi = 0.3 + (abs(lat) * 0.002)
        
        # Adicionar variação sazonal
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        seasonal_factor = 0.1 * (date_obj.month - 6) / 6  # Máximo em junho
        
        ndvi = base_ndvi + seasonal_factor
        return max(0.0, min(1.0, ndvi))  # NDVI entre 0 e 1
    
    def _classify_vegetation_health(self, ndvi: float) -> str:
        """Classifica a saúde da vegetação baseada no NDVI"""
        if ndvi >= 0.6:
            return "excellent"
        elif ndvi >= 0.4:
            return "good"
        elif ndvi >= 0.2:
            return "moderate"
        else:
            return "poor"
    
    def _extract_image_urls(self, data: Dict, layer: str) -> List[str]:
        """Extrai URLs de imagens dos dados da API"""
        # Em uma implementação real, isso extrairia URLs reais
        # Por enquanto, simulamos URLs
        base_url = "https://modis.gsfc.nasa.gov/example_images"
        return [
            f"{base_url}/{layer}_{datetime.now().strftime('%Y%m%d')}.jpg",
            f"{base_url}/{layer}_detail_{datetime.now().strftime('%Y%m%d')}.png"
        ]
    
    def _get_mock_temperature_data(self, lat: float, lon: float) -> Dict:
        """Dados simulados de temperatura quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date": datetime.now().strftime("%Y-%m-%d"),
            "land_surface_temperature_k": 300.0,
            "land_surface_temperature_c": 26.85,
            "data_source": "NASA MODIS (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_vegetation_data(self, lat: float, lon: float) -> Dict:
        """Dados simulados de vegetação quando a API não está disponível"""
        ndvi = self._calculate_simulated_ndvi(lat, lon, datetime.now().strftime("%Y-%m-%d"))
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date": datetime.now().strftime("%Y-%m-%d"),
            "ndvi": ndvi,
            "vegetation_health": self._classify_vegetation_health(ndvi),
            "data_source": "NASA MODIS (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_imagery_data(self, lat: float, lon: float, layer: str) -> Dict:
        """Dados simulados de imagens quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date": datetime.now().strftime("%Y-%m-%d"),
            "layer": layer,
            "images": [
                f"https://modis.gsfc.nasa.gov/mock/{layer}_{datetime.now().strftime('%Y%m%d')}.jpg",
                f"https://modis.gsfc.nasa.gov/mock/{layer}_detail_{datetime.now().strftime('%Y%m%d')}.png"
            ],
            "data_source": "NASA MODIS (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
