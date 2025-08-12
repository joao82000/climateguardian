"""
NASA GPM (Global Precipitation Measurement) Service
Fornece dados de precipitação em tempo real e históricos
"""

import os
import httpx
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class NASAGPMService:
    """Serviço para integração com NASA GPM API"""
    
    def __init__(self):
        self.api_key = os.getenv("NASA_API_KEY")
        self.base_url = "https://api.nasa.gov/planetary/earth/assets"
        self.gpm_url = "https://gpm.nasa.gov/api/v1"
        
        if not self.api_key:
            logger.warning("NASA_API_KEY não configurada")
    
    async def get_precipitation_data(
        self, 
        lat: float, 
        lon: float, 
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> Dict:
        """
        Obtém dados de precipitação para coordenadas específicas
        
        Args:
            lat: Latitude
            lon: Longitude
            start_date: Data de início (YYYY-MM-DD)
            end_date: Data de fim (YYYY-MM-DD)
        
        Returns:
            Dicionário com dados de precipitação
        """
        try:
            if not self.api_key:
                return self._get_mock_precipitation_data(lat, lon)
            
            # Configurar datas padrão se não fornecidas
            if not start_date:
                start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            if not end_date:
                end_date = datetime.now().strftime("%Y-%m-%d")
            
            # Construir URL da API
            params = {
                "lat": lat,
                "lon": lon,
                "date": start_date,
                "dim": 0.15,  # Dimensão da área em graus
                "api_key": self.api_key
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                # Processar dados da resposta
                precipitation_data = {
                    "coordinates": {"lat": lat, "lon": lon},
                    "date_range": {"start": start_date, "end": end_date},
                    "data": data.get("results", []),
                    "source": "NASA GPM",
                    "timestamp": datetime.now().isoformat()
                }
                
                return precipitation_data
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Erro HTTP na API NASA GPM: {e}")
            return self._get_mock_precipitation_data(lat, lon)
        except Exception as e:
            logger.error(f"Erro ao obter dados da NASA GPM: {e}")
            return self._get_mock_precipitation_data(lat, lon)
    
    async def get_historical_precipitation(
        self, 
        lat: float, 
        lon: float, 
        days: int = 30
    ) -> Dict:
        """
        Obtém dados históricos de precipitação
        
        Args:
            lat: Latitude
            lon: Longitude
            days: Número de dias para buscar
        
        Returns:
            Dicionário com dados históricos
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        return await self.get_precipitation_data(
            lat, lon, 
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d")
        )
    
    async def get_precipitation_forecast(
        self, 
        lat: float, 
        lon: float
    ) -> Dict:
        """
        Obtém previsão de precipitação (simulado com dados históricos)
        
        Args:
            lat: Latitude
            lon: Longitude
        
        Returns:
            Dicionário com previsão de precipitação
        """
        # Como a API da NASA não fornece previsões diretas,
        # usamos dados históricos para simular tendências
        historical_data = await self.get_historical_precipitation(lat, lon, 7)
        
        # Simular previsão baseada em padrões históricos
        forecast_data = {
            "coordinates": {"lat": lat, "lon": lon},
            "forecast_type": "simulated_based_on_historical",
            "period": "7_days",
            "data": self._simulate_forecast(historical_data),
            "source": "NASA GPM (simulated)",
            "timestamp": datetime.now().isoformat(),
            "disclaimer": "Esta é uma simulação baseada em padrões históricos"
        }
        
        return forecast_data
    
    def _get_mock_precipitation_data(self, lat: float, lon: float) -> Dict:
        """Dados simulados quando a API não está disponível"""
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "date_range": {
                "start": (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d"),
                "end": datetime.now().strftime("%Y-%m-%d")
            },
            "data": [
                {
                    "date": (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d"),
                    "precipitation_mm": round(10 + (i * 2.5), 1),
                    "confidence": "simulated"
                }
                for i in range(7, 0, -1)
            ],
            "source": "NASA GPM (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados - API não disponível"
        }
    
    def _simulate_forecast(self, historical_data: Dict) -> List[Dict]:
        """Simula previsão baseada em dados históricos"""
        if not historical_data.get("data"):
            return []
        
        # Calcular média e tendência
        precip_values = [item.get("precipitation_mm", 0) for item in historical_data["data"]]
        if len(precip_values) < 2:
            return []
        
        avg_precip = sum(precip_values) / len(precip_values)
        trend = (precip_values[-1] - precip_values[0]) / len(precip_values)
        
        # Gerar previsão para próximos 7 dias
        forecast = []
        for i in range(1, 8):
            # Aplicar tendência e variação aleatória
            predicted_value = avg_precip + (trend * i) + (i * 0.5)
            predicted_value = max(0, predicted_value)  # Precipitação não pode ser negativa
            
            forecast.append({
                "date": (datetime.now() + timedelta(days=i)).strftime("%Y-%m-%d"),
                "precipitation_mm": round(predicted_value, 1),
                "confidence": "medium",
                "method": "trend_analysis"
            })
        
        return forecast
    
    async def get_water_vapor_data(self, lat: float, lon: float) -> Dict:
        """
        Obtém dados de vapor d'água (simulado)
        
        Args:
            lat: Latitude
            lon: Longitude
        
        Returns:
            Dicionário com dados de vapor d'água
        """
        # Simular dados de vapor d'água
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "water_vapor_kg_m2": round(25 + (lat * 0.1), 2),
            "relative_humidity_percent": round(60 + (lon * 0.05), 1),
            "source": "NASA GPM (simulated)",
            "timestamp": datetime.now().isoformat(),
            "note": "Dados simulados para demonstração"
        }
