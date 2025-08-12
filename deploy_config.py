#!/usr/bin/env python3
"""
Configuração de Deploy para ClimateGuardian
"""

import os
from pathlib import Path

# Configurações de Deploy
DEPLOY_CONFIG = {
    "render": {
        "name": "climateguardian",
        "environment": "python",
        "plan": "free",
        "build_command": "pip install -r requirements.txt",
        "start_command": "uvicorn backend.main:app --host 0.0.0.0 --port $PORT",
        "env_vars": {
            "PYTHON_VERSION": "3.11.0",
            "PORT": "8000",
            "HOST": "0.0.0.0",
            "DEBUG": "false"
        }
    },
    "railway": {
        "start_command": "uvicorn backend.main:app --host 0.0.0.0 --port $PORT",
        "healthcheck_path": "/health"
    },
    "heroku": {
        "buildpacks": ["heroku/python"],
        "formation": {
            "web": {
                "quantity": 1,
                "size": "free"
            }
        }
    }
}

# Variáveis de Ambiente Necessárias
REQUIRED_ENV_VARS = [
    "NASA_API_KEY",
    "OPENWEATHERMAP_API_KEY"
]

# Variáveis de Ambiente Opcionais
OPTIONAL_ENV_VARS = [
    "SECRET_KEY",
    "DEBUG",
    "HOST",
    "PORT"
]

def check_environment():
    """Verifica se as variáveis de ambiente estão configuradas"""
    print("🔍 Verificando configuração do ambiente...")
    
    missing_vars = []
    for var in REQUIRED_ENV_VARS:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Variáveis obrigatórias não configuradas: {', '.join(missing_vars)}")
        print("💡 Configure-as no arquivo .env ou nas variáveis de ambiente")
        return False
    
    print("✅ Todas as variáveis obrigatórias estão configuradas")
    return True

def show_deploy_instructions(platform="render"):
    """Mostra instruções de deploy para a plataforma especificada"""
    if platform not in DEPLOY_CONFIG:
        print(f"❌ Plataforma {platform} não suportada")
        return
    
    config = DEPLOY_CONFIG[platform]
    print(f"\n🚀 Instruções de Deploy para {platform.upper()}")
    print("=" * 50)
    
    if platform == "render":
        print("1. Acesse render.com e faça login")
        print("2. Clique em 'New +' → 'Web Service'")
        print("3. Conecte seu repositório GitHub")
        print("4. Configure o serviço:")
        print(f"   - Name: {config['name']}")
        print(f"   - Environment: {config['environment']}")
        print(f"   - Build Command: {config['build_command']}")
        print(f"   - Start Command: {config['start_command']}")
        print("5. Configure as variáveis de ambiente")
        print("6. Clique em 'Create Web Service'")
    
    elif platform == "railway":
        print("1. Acesse railway.app e faça login")
        print("2. Clique em 'New Project'")
        print("3. Selecione 'Deploy from GitHub repo'")
        print("4. Escolha seu repositório")
        print("5. Railway detectará automaticamente a configuração")
        print("6. Configure as variáveis de ambiente")
    
    elif platform == "heroku":
        print("1. Instale o Heroku CLI")
        print("2. Faça login: heroku login")
        print("3. Crie o app: heroku create")
        print("4. Configure as variáveis de ambiente")
        print("5. Deploy: git push heroku main")

def generate_env_template():
    """Gera um template do arquivo .env"""
    env_file = Path(".env")
    if env_file.exists():
        print("⚠️  Arquivo .env já existe")
        return
    
    template = """# ClimateGuardian - Configuração de Ambiente
# Copie este arquivo para .env e preencha com suas chaves de API

# Configurações do Servidor
DEBUG=false
HOST=0.0.0.0
PORT=8000

# Chaves de API (obrigatórias para funcionalidade completa)
NASA_API_KEY=your_nasa_api_key_here
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here

# Chave Secreta (gerada automaticamente se não fornecida)
SECRET_KEY=your_secret_key_here

# Configurações de Log
LOG_LEVEL=info

# Configurações de Cache
CACHE_TTL=300

# Configurações de Rate Limiting
RATE_LIMIT_PER_MINUTE=60
"""
    
    with open(".env", "w", encoding="utf-8") as f:
        f.write(template)
    
    print("✅ Arquivo .env criado com sucesso")
    print("💡 Edite-o com suas chaves de API")

def main():
    """Função principal"""
    print("🌍 ClimateGuardian - Configuração de Deploy")
    print("=" * 50)
    
    # Verificar ambiente
    if not check_environment():
        print("\n💡 Para configurar o ambiente:")
        print("1. Copie env.example para .env")
        print("2. Edite .env com suas chaves de API")
        print("3. Execute este script novamente")
        return
    
    # Mostrar opções de deploy
    print("\n🎯 Plataformas de Deploy Suportadas:")
    print("1. Render.com (Recomendado - Gratuito)")
    print("2. Railway.app (Rápido - Gratuito)")
    print("3. Heroku (Tradicional - Pago)")
    
    choice = input("\nEscolha uma plataforma (1-3) ou Enter para Render: ").strip()
    
    platforms = {
        "1": "render",
        "2": "railway", 
        "3": "heroku"
    }
    
    platform = platforms.get(choice, "render")
    show_deploy_instructions(platform)
    
    print(f"\n📚 Documentação completa: DEPLOY_ONLINE.md")
    print(f"🔑 Como obter chaves: OBTER_CHAVES_API.md")

if __name__ == "__main__":
    main()
