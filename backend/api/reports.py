from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Dict, Any, Optional
from datetime import datetime
import reportlab
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from io import BytesIO
import logging

router = APIRouter()
templates = Jinja2Templates(directory="backend/templates")

logger = logging.getLogger(__name__)

class ReportRequest(BaseModel):
    location: Dict[str, float]
    weather_data: Dict[str, Any]
    timestamp: str
    custom_title: Optional[str] = None
    include_charts: Optional[bool] = True

@router.post("/report")
async def generate_report(request: ReportRequest):
    """
    Gera um relatório PDF detalhado com dados climáticos
    """
    try:
        # Criar PDF com reportlab
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        story = []
        styles = getSampleStyleSheet()
        
        # Título
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=1  # Centralizado
        )
        title = Paragraph(request.custom_title or "Relatório Climático", title_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Dados da localização
        location_text = f"Localização: {request.location.get('lat', 'N/A')}°, {request.location.get('lon', 'N/A')}°"
        story.append(Paragraph(location_text, styles['Normal']))
        story.append(Spacer(1, 20))
        
        # Dados climáticos
        weather_data = request.weather_data
        if 'current' in weather_data:
            current = weather_data['current']
            weather_info = [
                ['Temperatura', f"{current.get('temp', 'N/A')}°C"],
                ['Umidade', f"{current.get('humidity', 'N/A')}%"],
                ['Vento', f"{current.get('wind_speed', 'N/A')} km/h"],
                ['Pressão', f"{current.get('pressure', 'N/A')} hPa"]
            ]
            
            weather_table = Table(weather_info)
            weather_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(weather_table)
            story.append(Spacer(1, 20))
        
        # Gerar PDF
        doc.build(story)
        pdf_content = buffer.getvalue()
        buffer.close()
        
        # Retornar PDF como resposta
        from fastapi.responses import Response
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=climateguardian-report-{datetime.now().strftime('%Y%m%d-%H%M%S')}.pdf"
            }
        )
        
    except Exception as e:
        logger.error(f"Erro ao gerar relatório PDF: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao gerar relatório PDF: {str(e)}"
        )

@router.get("/report/preview")
async def preview_report(request: Request):
    """
    Visualização prévia do relatório em HTML
    """
    try:
        # Dados de exemplo para preview
        sample_data = {
            "location": {"lat": -23.5505, "lon": -46.6333},
            "weather_data": {
                "current": {
                    "temp": 25.5,
                    "humidity": 65,
                    "wind_speed": 12.3,
                    "pressure": 1013.2
                },
                "forecast": [
                    {"dt": 1640995200, "temp": 26.1, "weather": [{"main": "Clear"}]},
                    {"dt": 1641081600, "temp": 24.8, "weather": [{"main": "Clouds"}]}
                ]
            },
            "timestamp": datetime.now().isoformat(),
            "report_date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "custom_title": "Relatório Climático - Preview",
            "include_charts": True
        }
        
        return templates.TemplateResponse(
            "report_template.html",
            {"request": request, "data": sample_data}
        )
        
    except Exception as e:
        logger.error(f"Erro ao gerar preview: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao gerar preview: {str(e)}"
        )
