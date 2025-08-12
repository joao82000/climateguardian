"""
Nominatim Service (OpenStreetMap)
Fornece serviços de geocodificação e geocodificação reversa
"""

import os
import httpx
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import logging
import time
import asyncio

logger = logging.getLogger(__name__)

class NominatimService:
    """Serviço para integração com Nominatim (OpenStreetMap) API"""
    
    def __init__(self):
        self.base_url = "https://nominatim.openstreetmap.org"
        self.user_agent = "ClimateGuardian/1.0"
        self.rate_limit_delay = 1.0  # Delay entre requisições para respeitar rate limit
        
    async def geocode(
        self, 
        query: str,
        limit: int = 5,
        countrycodes: Optional[List[str]] = None
    ) -> Dict:
        """
        Converte endereço/texto em coordenadas geográficas
        
        Args:
            query: Endereço ou nome do local para geocodificar
            limit: Número máximo de resultados
            countrycodes: Lista de códigos de país para filtrar (ex: ['br', 'us'])
        
        Returns:
            Dicionário com resultados de geocodificação
        """
        try:
            # Construir parâmetros da API
            params = {
                "q": query,
                "format": "json",
                "limit": limit,
                "addressdetails": 1,
                "extratags": 1,
                "namedetails": 1
            }
            
            if countrycodes:
                params["countrycodes"] = ",".join(countrycodes)
            
            # Headers para respeitar rate limit
            headers = {
                "User-Agent": self.user_agent
            }
            
            url = f"{self.base_url}/search"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params, headers=headers)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar resultados
                geocoding_results = {
                    "query": query,
                    "results_count": len(data),
                    "results": self._process_geocoding_results(data),
                    "data_source": "Nominatim (OpenStreetMap)",
                    "timestamp": datetime.now().isoformat()
                }
                
                # Delay para respeitar rate limit
                await self._rate_limit_delay()
                
                return geocoding_results
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API Nominatim: {e}")
            return self._get_mock_geocoding_results(query)
        except Exception as e:
            logger.error(f"Erro ao geocodificar: {e}")
            return self._get_mock_geocoding_results(query)
    
    async def reverse_geocode(
        self, 
        lat: float, 
        lon: float,
        zoom: int = 18
    ) -> Dict:
        """
        Converte coordenadas geográficas em endereço
        
        Args:
            lat: Latitude
            lon: Longitude
            zoom: Nível de zoom para detalhamento do endereço
        
        Returns:
            Dicionário com resultado de geocodificação reversa
        """
        try:
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "format": "json",
                "zoom": zoom,
                "addressdetails": 1,
                "extratags": 1,
                "namedetails": 1
            }
            
            # Headers para respeitar rate limit
            headers = {
                "User-Agent": self.user_agent
            }
            
            url = f"{self.base_url}/reverse"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params, headers=headers)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar resultado
                reverse_geocoding_result = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "zoom": zoom,
                    "result": self._process_reverse_geocoding_result(data),
                    "data_source": "Nominatim (OpenStreetMap)",
                    "timestamp": datetime.now().isoformat()
                }
                
                # Delay para respeitar rate limit
                await self._rate_limit_delay()
                
                return reverse_geocoding_result
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API Nominatim: {e}")
            return self._get_mock_reverse_geocoding_result(lat, lon)
        except Exception as e:
            logger.error(f"Erro ao fazer geocodificação reversa: {e}")
            return self._get_mock_reverse_geocoding_result(lat, lon)
    
    async def search_nearby(
        self, 
        lat: float, 
        lon: float,
        radius: float = 1000,
        limit: int = 10
    ) -> Dict:
        """
        Busca locais próximos a coordenadas específicas
        
        Args:
            lat: Latitude
            lon: Longitude
            radius: Raio de busca em metros
            limit: Número máximo de resultados
        
        Returns:
            Dicionário com locais próximos
        """
        try:
            # Construir parâmetros da API
            params = {
                "lat": lat,
                "lon": lon,
                "radius": radius,
                "format": "json",
                "limit": limit,
                "addressdetails": 1
            }
            
            # Headers para respeitar rate limit
            headers = {
                "User-Agent": self.user_agent
            }
            
            url = f"{self.base_url}/search"
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params, headers=headers)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar resultados
                nearby_results = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "radius_meters": radius,
                    "results_count": len(data),
                    "results": self._process_geocoding_results(data),
                    "data_source": "Nominatim (OpenStreetMap)",
                    "timestamp": datetime.now().isoformat()
                }
                
                # Delay para respeitar rate limit
                await self._rate_limit_delay()
                
                return nearby_results
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API Nominatim: {e}")
            return self._get_mock_nearby_results(lat, lon, radius)
        except Exception as e:
            logger.error(f"Erro ao buscar locais próximos: {e}")
            return self._get_mock_nearby_results(lat, lon, radius)
    
    def _process_geocoding_results(self, results: List[Dict]) -> List[Dict]:
        """Processa resultados de geocodificação"""
        processed_results = []
        
        for result in results:
            processed_result = {
                "place_id": result.get("place_id"),
                "osm_id": result.get("osm_id"),
                "osm_type": result.get("osm_type"),
                "display_name": result.get("display_name"),
                "coordinates": {
                    "lat": float(result.get("lat", 0)),
                    "lon": float(result.get("lon", 0))
                },
                "boundingbox": result.get("boundingbox"),
                "address": result.get("address", {}),
                "extratags": result.get("extratags", {}),
                "namedetails": result.get("namedetails", {}),
                "importance": result.get("importance", 0),
                "type": result.get("type", ""),
                "class": result.get("class", "")
            }
            
            processed_results.append(processed_result)
        
        return processed_results
    
    def _process_reverse_geocoding_result(self, result: Dict) -> Dict:
        """Processa resultado de geocodificação reversa"""
        return {
            "place_id": result.get("place_id"),
            "osm_id": result.get("osm_id"),
            "osm_type": result.get("osm_type"),
            "display_name": result.get("display_name"),
            "address": result.get("address", {}),
            "extratags": result.get("extratags", {}),
            "namedetails": result.get("namedetails", {}),
            "type": result.get("type", ""),
            "class": result.get("class", "")
        }
    
    async def _rate_limit_delay(self):
        """Delay para respeitar rate limit da API"""
        await asyncio.sleep(self.rate_limit_delay)
    
    def _get_mock_geocoding_results(self, query: str) -> Dict:
        """Resultados simulados de geocodificação quando a API não está disponível"""
        return {
            "query": query,
            "results_count": 1,
            "results": [
                {
                    "place_id": "mock_123",
                    "osm_id": "mock_456",
                    "osm_type": "node",
                    "display_name": f"{query}, Localização simulada, BR",
                    "coordinates": {"lat": -23.5505, "lon": -46.6333},
                    "boundingbox": ["-23.5505", "-23.5505", "-46.6333", "-46.6333"],
                    "address": {
                        "city": query,
                        "country": "Brasil",
                        "country_code": "br"
                    },
                    "extratags": {},
                    "namedetails": {},
                    "importance": 0.5,
                    "type": "city",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap) (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_reverse_geocoding_result(self, lat: float, lon: float) -> Dict:
        """Resultado simulado de geocodificação reversa quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "zoom": 18,
            "result": {
                "place_id": "mock_reverse_123",
                "osm_id": "mock_reverse_456",
                "osm_type": "node",
                "display_name": f"Localização simulada, Coordenadas: {lat}, {lon}",
                "address": {
                    "city": "Cidade simulada",
                    "state": "Estado simulado",
                    "country": "Brasil",
                    "country_code": "br"
                },
                "extratags": {},
                "namedetails": {},
                "type": "place",
                "class": "place"
            },
            "data_source": "Nominatim (OpenStreetMap) (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _get_mock_nearby_results(self, lat: float, lon: float, radius: float) -> Dict:
        """Resultados simulados de busca próxima quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "radius_meters": radius,
            "results_count": 3,
            "results": [
                {
                    "place_id": "mock_nearby_1",
                    "osm_id": "mock_nearby_1",
                    "osm_type": "node",
                    "display_name": "Local próximo 1, Localização simulada, BR",
                    "coordinates": {"lat": lat + 0.001, "lon": lon + 0.001},
                    "boundingbox": [str(lat + 0.001), str(lat + 0.001), str(lon + 0.001), str(lon + 0.001)],
                    "address": {"city": "Local próximo 1", "country": "Brasil", "country_code": "br"},
                    "extratags": {},
                    "namedetails": {},
                    "importance": 0.3,
                    "type": "place",
                    "class": "place"
                },
                {
                    "place_id": "mock_nearby_2",
                    "osm_id": "mock_nearby_2",
                    "osm_type": "node",
                    "display_name": "Local próximo 2, Localização simulada, BR",
                    "coordinates": {"lat": lat - 0.001, "lon": lon - 0.001},
                    "boundingbox": [str(lat - 0.001), str(lat - 0.001), str(lon - 0.001), str(lon - 0.001)],
                    "address": {"city": "Local próximo 2", "country": "Brasil", "country_code": "br"},
                    "extratags": {},
                    "namedetails": {},
                    "importance": 0.2,
                    "type": "place",
                    "class": "place"
                }
            ],
            "data_source": "Nominatim (OpenStreetMap) (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
