"""
ClimateGuardian - Backend Principal
Sistema de monitoramento climático em tempo real
"""

import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import httpx
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path

# Carregar variáveis de ambiente
load_dotenv()

# Configurações
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))

# Cache simples em memória
CACHE = {}
CACHE_TTL = 300  # 5 minutos

def get_cached_data(key: str):
    """Obter dados do cache se ainda válidos"""
    if key in CACHE:
        data, timestamp = CACHE[key]
        if (datetime.now().timestamp() - timestamp) < CACHE_TTL:
            return data
        else:
            del CACHE[key]
    return None

def set_cached_data(key: str, data: dict):
    """Salvar dados no cache"""
    CACHE[key] = (data, datetime.now().timestamp())

# Configuração do FastAPI
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 ClimateGuardian iniciando...")
    yield
    # Shutdown
    print("🛑 ClimateGuardian encerrando...")

app = FastAPI(
    title="ClimateGuardian API",
    description="Sistema de monitoramento climático em tempo real com dados da NASA",
    version="1.0.0",
    docs_url="/docs" if DEBUG else None,
    redoc_url="/redoc" if DEBUG else None,
    lifespan=lifespan
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios específicos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar arquivos estáticos do frontend
frontend_path = Path(__file__).parent.parent / "frontend"
if frontend_path.exists():
    print(f"✅ Diretório frontend encontrado: {frontend_path}")
    app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")
    
    # Servir arquivos estáticos diretamente também
    @app.get("/styles.css")
    async def serve_css():
        css_file = frontend_path / "styles.css"
        if css_file.exists():
            return FileResponse(css_file, media_type="text/css")
        raise HTTPException(status_code=404, detail="CSS não encontrado")
    
    @app.get("/app.js")
    async def serve_js():
        js_file = frontend_path / "app.js"
        if js_file.exists():
            return FileResponse(js_file, media_type="application/javascript")
        raise HTTPException(status_code=404, detail="JavaScript não encontrado")
    
    @app.get("/logo.svg")
    async def serve_logo():
        logo_file = frontend_path / "logo.svg"
        if logo_file.exists():
            return FileResponse(logo_file, media_type="image/svg+xml")
        raise HTTPException(status_code=404, detail="Logo não encontrado")
else:
    print("⚠️  Diretório frontend não encontrado")

# Configuração de templates
templates_path = Path(__file__).parent / "templates"
if templates_path.exists():
    templates = Jinja2Templates(directory=str(templates_path))
else:
    templates = None
    print("⚠️  Diretório templates não encontrado")

# Cliente HTTP assíncrono
http_client = httpx.AsyncClient(timeout=30.0)

@app.on_event("shutdown")
async def shutdown_event():
    await http_client.aclose()

# Importar rotas da API
try:
    from backend.api import geocode, weather, satellite, alerts, reports
    
    # Incluir rotas
    app.include_router(geocode.router, prefix="/api", tags=["Geocoding"])
    app.include_router(weather.router, prefix="/api", tags=["Weather"])
    app.include_router(satellite.router, prefix="/api", tags=["Satellite"])
    app.include_router(alerts.router, prefix="/api", tags=["Alerts"])
    app.include_router(reports.router, prefix="/api", tags=["Reports"])
    print("✅ APIs carregadas com sucesso")
except ImportError as e:
    print(f"⚠️  Erro ao carregar APIs: {e}")

@app.get("/", response_class=HTMLResponse)
async def root():
    """Página inicial com redirecionamento para o frontend"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ClimateGuardian</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                text-align: center; 
                padding: 50px; 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                margin: 0;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container { 
                max-width: 600px; 
                margin: 0 auto; 
                background: rgba(255, 255, 255, 0.1);
                padding: 40px;
                border-radius: 20px;
                backdrop-filter: blur(10px);
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            }
            h1 { font-size: 3rem; margin-bottom: 20px; }
            p { font-size: 1.2rem; margin-bottom: 15px; opacity: 0.9; }
            .btn { 
                display: inline-block; 
                padding: 15px 30px; 
                background: rgba(255, 255, 255, 0.2); 
                color: white; 
                text-decoration: none; 
                border-radius: 25px; 
                margin: 10px; 
                border: 2px solid rgba(255, 255, 255, 0.3);
                transition: all 0.3s ease;
                font-weight: 600;
            }
            .btn:hover { 
                background: rgba(255, 255, 255, 0.3); 
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🌍 ClimateGuardian</h1>
            <p>Sistema de monitoramento climático em tempo real</p>
            <p>Utilizando dados da NASA e parceiros confiáveis</p>
            <br>
            <a href="/frontend" class="btn">🌤️ Acessar Aplicação</a>
            <a href="/docs" class="btn">📚 Documentação API</a>
        </div>
    </body>
    </html>
    """

@app.get("/health")
async def health_check():
    """Endpoint de verificação de saúde da aplicação"""
    return {
        "status": "healthy",
        "service": "ClimateGuardian",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "backend_available": True,
        "apis_loaded": "backend.api" in str(app.routes)
    }

@app.get("/frontend", response_class=HTMLResponse)
async def serve_frontend():
    """Servir o frontend principal"""
    try:
        frontend_file = frontend_path / "index.html"
        if frontend_file.exists():
            with open(frontend_file, "r", encoding="utf-8") as f:
                return HTMLResponse(content=f.read())
        else:
            return HTMLResponse(
                content="""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>ClimateGuardian - Frontend não encontrado</title>
                    <meta charset="utf-8">
                    <style>
                        body { 
                            font-family: Arial, sans-serif; 
                            text-align: center; 
                            padding: 50px; 
                            background: #f8f9fa;
                        }
                        .error-container {
                            background: white;
                            padding: 40px;
                            border-radius: 10px;
                            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                            max-width: 500px;
                            margin: 0 auto;
                        }
                        .error-icon { font-size: 4rem; color: #dc3545; }
                        h1 { color: #dc3545; }
                        .btn { 
                            display: inline-block; 
                            padding: 10px 20px; 
                            background: #007bff; 
                            color: white; 
                            text-decoration: none; 
                            border-radius: 5px; 
                            margin-top: 20px;
                        }
                    </style>
                </head>
                <body>
                    <div class="error-container">
                        <div class="error-icon">⚠️</div>
                        <h1>Frontend não encontrado</h1>
                        <p>O arquivo index.html não foi encontrado no diretório frontend.</p>
                        <p>Verifique se o projeto foi configurado corretamente.</p>
                        <a href="/" class="btn">Voltar ao início</a>
                    </div>
                </body>
                </html>
                """,
                status_code=404
            )
    except Exception as e:
        return HTMLResponse(
            content=f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>ClimateGuardian - Erro</title>
                <meta charset="utf-8">
            </head>
            <body>
                <h1>🌍 ClimateGuardian</h1>
                <p>Erro ao carregar o frontend: {str(e)}</p>
                <p><a href="/">Voltar ao início</a></p>
            </body>
            </html>
            """,
            status_code=500
        )

@app.get("/frontend/{file_path:path}")
async def serve_frontend_files(file_path: str):
    """Servir arquivos estáticos do frontend (CSS, JS, etc.)"""
    try:
        file_path_obj = frontend_path / file_path
        if file_path_obj.exists() and file_path_obj.is_file():
            return FileResponse(file_path_obj)
        else:
            raise HTTPException(status_code=404, detail="Arquivo não encontrado")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao servir arquivo: {str(e)}")



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host=HOST,
        port=PORT,
        reload=DEBUG,
        log_level="info" if DEBUG else "warning"
    )
