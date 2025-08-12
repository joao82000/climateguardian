"""
Alerts API
Endpoints para detecção de eventos extremos e recomendações
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List, Dict
from pydantic import BaseModel
from backend.services.nasa_gpm import NASAGPMService
from backend.services.nasa_modis import NASAMODISService
from backend.services.openweathermap import OpenWeatherMapService
from datetime import datetime, timedelta
import asyncio

router = APIRouter()
nasa_gpm_service = NASAGPMService()
nasa_modis_service = NASAMODISService()
openweathermap_service = OpenWeatherMapService()

class AlertResponse(BaseModel):
    """Modelo de resposta para alertas"""
    coordinates: dict
    timestamp: str
    alerts: List[dict]
    risk_level: str
    recommendations: List[str]
    data_sources: List[str]

class RiskAssessmentResponse(BaseModel):
    """Modelo de resposta para avaliação de risco"""
    coordinates: dict
    timestamp: str
    risk_factors: List[dict]
    overall_risk: str
    risk_score: float
    data_sources: List[str]

@router.get("/alerts", response_model=AlertResponse)
async def get_climate_alerts(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    include_historical: bool = Query(False, description="Incluir análise histórica")
):
    """
    Detecta eventos climáticos extremos e fornece alertas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        include_historical: Incluir análise histórica para contexto
    
    Returns:
        Alertas climáticos e recomendações
    """
    try:
        # Coletar dados de múltiplas fontes
        current_weather_task = openweathermap_service.get_current_weather(lat, lon)
        nasa_precipitation_task = nasa_gpm_service.get_precipitation_data(lat, lon)
        nasa_temperature_task = nasa_modis_service.get_land_surface_temperature(lat, lon)
        nasa_vegetation_task = nasa_modis_service.get_vegetation_index(lat, lon)
        air_quality_task = openweathermap_service.get_air_pollution(lat, lon)
        
        # Aguardar todas as tarefas
        current_weather, nasa_precipitation, nasa_temperature, nasa_vegetation, air_quality = await asyncio.gather(
            current_weather_task,
            nasa_precipitation_task,
            nasa_temperature_task,
            nasa_vegetation_task,
            air_quality_task
        )
        
        # Analisar dados para detectar alertas
        alerts = await _analyze_climate_data(
            current_weather, nasa_precipitation, nasa_temperature, nasa_vegetation, air_quality
        )
        
        # Determinar nível de risco
        risk_level = _determine_risk_level(alerts)
        
        # Gerar recomendações
        recommendations = _generate_recommendations(alerts, risk_level)
        
        # Construir resposta
        alert_response = {
            "coordinates": {"lat": lat, "lon": lon},
            "timestamp": datetime.now().isoformat(),
            "alerts": alerts,
            "risk_level": risk_level,
            "recommendations": recommendations,
            "data_sources": [
                "OpenWeatherMap",
                "NASA GPM",
                "NASA MODIS"
            ]
        }
        
        return AlertResponse(**alert_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter alertas para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/alerts/risk-assessment", response_model=RiskAssessmentResponse)
async def get_risk_assessment(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    days: int = Query(7, ge=1, le=30, description="Período de análise em dias")
):
    """
    Avalia risco climático para coordenadas específicas
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        days: Período de análise em dias (1-30)
    
    Returns:
        Avaliação detalhada de risco climático
    """
    try:
        # Coletar dados históricos e atuais
        current_weather = await openweathermap_service.get_current_weather(lat, lon)
        temperature_history = await nasa_modis_service.get_historical_temperature(lat, lon, days)
        precipitation_history = await nasa_gpm_service.get_historical_precipitation(lat, lon, days)
        
        # Analisar fatores de risco
        risk_factors = await _analyze_risk_factors(
            current_weather, temperature_history, precipitation_history, days
        )
        
        # Calcular pontuação de risco
        risk_score = _calculate_risk_score(risk_factors)
        
        # Determinar nível de risco geral
        overall_risk = _classify_overall_risk(risk_score)
        
        # Construir resposta
        risk_response = {
            "coordinates": {"lat": lat, "lon": lon},
            "timestamp": datetime.now().isoformat(),
            "risk_factors": risk_factors,
            "overall_risk": overall_risk,
            "risk_score": risk_score,
            "data_sources": [
                "OpenWeatherMap",
                "NASA MODIS",
                "NASA GPM"
            ]
        }
        
        return RiskAssessmentResponse(**risk_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao avaliar risco para coordenadas ({lat}, {lon}): {str(e)}"
        )

@router.get("/alerts/early-warning")
async def get_early_warning(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    forecast_days: int = Query(5, ge=1, le=7, description="Dias de previsão")
):
    """
    Sistema de alerta antecipado para eventos climáticos
    
    Args:
        lat: Latitude (-90 a 90)
        lon: Longitude (-180 a 180)
        forecast_days: Dias de previsão (1-7)
    
    Returns:
        Alertas antecipados e previsões
    """
    try:
        # Obter previsões
        weather_forecast = await openweathermap_service.get_forecast(lat, lon)
        precipitation_forecast = await nasa_gpm_service.get_precipitation_forecast(lat, lon)
        
        # Analisar tendências para alertas antecipados
        early_warnings = _analyze_forecast_trends(
            weather_forecast, precipitation_forecast, forecast_days
        )
        
        return {
            "coordinates": {"lat": lat, "lon": lon},
            "forecast_period": f"{forecast_days} dias",
            "early_warnings": early_warnings,
            "timestamp": datetime.now().isoformat(),
            "data_sources": [
                "OpenWeatherMap",
                "NASA GPM"
            ]
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao obter alertas antecipados para coordenadas ({lat}, {lon}): {str(e)}"
        )

async def _analyze_climate_data(
    current_weather: Dict,
    nasa_precipitation: Dict,
    nasa_temperature: Dict,
    nasa_vegetation: Dict,
    air_quality: Dict
) -> List[Dict]:
    """Analisa dados climáticos para detectar alertas"""
    alerts = []
    
    # Verificar temperatura extrema
    current_temp = current_weather.get("temperature", {}).get("current", 0)
    if current_temp > 35:  # > 35°C
        alerts.append({
            "type": "extreme_temperature",
            "severity": "high",
            "description": f"Temperatura extremamente alta: {current_temp}°C",
            "impact": "Risco de insolação e estresse térmico",
            "timestamp": datetime.now().isoformat()
        })
    elif current_temp < 0:  # < 0°C
        alerts.append({
            "type": "extreme_temperature",
            "severity": "medium",
            "description": f"Temperatura extremamente baixa: {current_temp}°C",
            "impact": "Risco de hipotermia e congelamento",
            "timestamp": datetime.now().isoformat()
        })
    
    # Verificar precipitação extrema
    if nasa_precipitation.get("data"):
        recent_precip = nasa_precipitation["data"][-1].get("precipitation_mm", 0)
        if recent_precip > 50:  # > 50mm
            alerts.append({
                "type": "extreme_precipitation",
                "severity": "high",
                "description": f"Precipitação extrema: {recent_precip}mm",
                "impact": "Risco de enchentes e deslizamentos",
                "timestamp": datetime.now().isoformat()
            })
    
    # Verificar qualidade do ar
    aqi = air_quality.get("aqi", 0)
    if aqi >= 4:  # Moderado ou pior
        severity = "high" if aqi >= 5 else "medium"
        alerts.append({
            "type": "poor_air_quality",
            "severity": severity,
            "description": f"Qualidade do ar ruim (AQI: {aqi})",
            "impact": "Risco para saúde respiratória",
            "timestamp": datetime.now().isoformat()
        })
    
    # Verificar saúde da vegetação
    vegetation_health = nasa_vegetation.get("vegetation_health", "unknown")
    if vegetation_health == "poor":
        alerts.append({
            "type": "vegetation_stress",
            "severity": "medium",
            "description": "Estresse na vegetação detectado",
            "impact": "Possível seca ou degradação ambiental",
            "timestamp": datetime.now().isoformat()
        })
    
    # Verificar ventos fortes
    wind_speed = current_weather.get("wind", {}).get("speed", 0)
    if wind_speed > 20:  # > 20 m/s
        alerts.append({
            "type": "strong_winds",
            "severity": "medium",
            "description": f"Ventos fortes: {wind_speed} m/s",
            "impact": "Risco de danos estruturais",
            "timestamp": datetime.now().isoformat()
        })
    
    return alerts

def _determine_risk_level(alerts: List[Dict]) -> str:
    """Determina o nível de risco baseado nos alertas"""
    if not alerts:
        return "low"
    
    high_severity_count = sum(1 for alert in alerts if alert.get("severity") == "high")
    medium_severity_count = sum(1 for alert in alerts if alert.get("severity") == "medium")
    
    if high_severity_count > 0:
        return "critical"
    elif high_severity_count > 0 or medium_severity_count > 2:
        return "high"
    elif medium_severity_count > 0:
        return "medium"
    else:
        return "low"

def _generate_recommendations(alerts: List[Dict], risk_level: str) -> List[str]:
    """Gera recomendações baseadas nos alertas e nível de risco"""
    recommendations = []
    
    # Recomendações baseadas no nível de risco
    if risk_level == "critical":
        recommendations.extend([
            "Evite sair de casa se possível",
            "Monitore alertas oficiais constantemente",
            "Tenha um plano de evacuação pronto"
        ])
    elif risk_level == "high":
        recommendations.extend([
            "Reduza atividades ao ar livre",
            "Monitore condições climáticas",
            "Tenha suprimentos de emergência"
        ])
    elif risk_level == "medium":
        recommendations.extend([
            "Fique atento às condições climáticas",
            "Evite atividades ao ar livre em condições adversas"
        ])
    else:
        recommendations.append("Condições climáticas normais - continue suas atividades")
    
    # Recomendações específicas baseadas nos alertas
    for alert in alerts:
        alert_type = alert.get("type", "")
        if alert_type == "extreme_temperature":
            if "alta" in alert.get("description", ""):
                recommendations.append("Mantenha-se hidratado e evite exposição prolongada ao sol")
            else:
                recommendations.append("Use roupas adequadas e evite exposição prolongada ao frio")
        elif alert_type == "extreme_precipitation":
            recommendations.append("Evite áreas propensas a enchentes e deslizamentos")
        elif alert_type == "poor_air_quality":
            recommendations.append("Use máscara ao sair e evite exercícios ao ar livre")
        elif alert_type == "strong_winds":
            recommendations.append("Evite estar próximo a estruturas instáveis")
    
    return list(set(recommendations))  # Remover duplicatas

async def _analyze_risk_factors(
    current_weather: Dict,
    temperature_history: Dict,
    precipitation_history: Dict,
    days: int
) -> List[Dict]:
    """Analisa fatores de risco climático"""
    risk_factors = []
    
    # Fator: Variação de temperatura
    if temperature_history.get("data"):
        temps = [item.get("temperature_c", 0) for item in temperature_history["data"]]
        temp_variance = max(temps) - min(temps) if temps else 0
        
        if temp_variance > 15:
            risk_factors.append({
                "factor": "temperature_variance",
                "value": temp_variance,
                "risk_level": "high" if temp_variance > 20 else "medium",
                "description": f"Variação de temperatura alta: {temp_variance:.1f}°C"
            })
    
    # Fator: Precipitação acumulada
    if precipitation_history.get("data"):
        total_precip = sum(item.get("precipitation_mm", 0) for item in precipitation_history["data"])
        
        if total_precip > 100:
            risk_factors.append({
                "factor": "accumulated_precipitation",
                "value": total_precip,
                "risk_level": "high" if total_precip > 200 else "medium",
                "description": f"Precipitação acumulada alta: {total_precip:.1f}mm"
            })
    
    # Fator: Temperatura atual extrema
    current_temp = current_weather.get("temperature", {}).get("current", 0)
    if abs(current_temp) > 30:
        risk_factors.append({
            "factor": "extreme_current_temperature",
            "value": current_temp,
            "risk_level": "high",
            "description": f"Temperatura atual extrema: {current_temp}°C"
        })
    
    # Fator: Umidade extrema
    humidity = current_weather.get("humidity", 0)
    if humidity > 90 or humidity < 20:
        risk_factors.append({
            "factor": "extreme_humidity",
            "value": humidity,
            "risk_level": "medium",
            "description": f"Umidade extrema: {humidity}%"
        })
    
    return risk_factors

def _calculate_risk_score(risk_factors: List[Dict]) -> float:
    """Calcula pontuação de risco baseada nos fatores"""
    if not risk_factors:
        return 0.0
    
    score = 0.0
    for factor in risk_factors:
        risk_level = factor.get("risk_level", "low")
        if risk_level == "high":
            score += 3.0
        elif risk_level == "medium":
            score += 2.0
        else:
            score += 1.0
    
    # Normalizar para 0-10
    max_possible_score = len(risk_factors) * 3.0
    normalized_score = (score / max_possible_score) * 10.0
    
    return round(normalized_score, 1)

def _classify_overall_risk(risk_score: float) -> str:
    """Classifica o risco geral baseado na pontuação"""
    if risk_score >= 7.0:
        return "critical"
    elif risk_score >= 5.0:
        return "high"
    elif risk_score >= 3.0:
        return "medium"
    else:
        return "low"

def _analyze_forecast_trends(
    weather_forecast: Dict,
    precipitation_forecast: Dict,
    forecast_days: int
) -> List[Dict]:
    """Analisa tendências de previsão para alertas antecipados"""
    early_warnings = []
    
    # Analisar tendência de temperatura
    if weather_forecast.get("forecast"):
        temps = [item.get("temperature", {}).get("current", 0) for item in weather_forecast["forecast"][:forecast_days]]
        if temps:
            temp_trend = temps[-1] - temps[0]
            if abs(temp_trend) > 10:
                early_warnings.append({
                    "type": "temperature_trend",
                    "severity": "medium",
                    "description": f"Tendência de temperatura: {'aumento' if temp_trend > 0 else 'diminuição'} de {abs(temp_trend):.1f}°C",
                    "forecast_days": forecast_days
                })
    
    # Analisar tendência de precipitação
    if precipitation_forecast.get("data"):
        precip_trend = precipitation_forecast["data"][-1].get("precipitation_mm", 0) - precipitation_forecast["data"][0].get("precipitation_mm", 0)
        if precip_trend > 20:
            early_warnings.append({
                "type": "precipitation_trend",
                "severity": "medium",
                "description": f"Tendência de aumento na precipitação: +{precip_trend:.1f}mm",
                "forecast_days": forecast_days
            })
    
    return early_warnings
