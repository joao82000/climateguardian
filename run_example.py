#!/usr/bin/env python3
"""
Script simples para executar o ClimateGuardian
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def check_python():
    """Verifica se o Python está instalado"""
    try:
        import uvicorn
        return True
    except ImportError:
        print("❌ Uvicorn não encontrado. Instalando dependências...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            return True
        except subprocess.CalledProcessError:
            print("❌ Erro ao instalar dependências")
            return False

def check_env_file():
    """Verifica se o arquivo .env existe"""
    if not Path(".env").exists():
        print("⚠️  Arquivo .env não encontrado")
        if Path("env.example").exists():
            print("📝 Criando arquivo .env a partir do exemplo...")
            try:
                if os.name == 'nt':  # Windows
                    subprocess.run(["copy", "env.example", ".env"], shell=True)
                else:  # Unix/Linux/macOS
                    subprocess.run(["cp", "env.example", ".env"])
                print("✅ Arquivo .env criado")
                print("💡 Edite o arquivo .env com suas chaves de API")
            except Exception as e:
                print(f"❌ Erro ao criar .env: {e}")
        else:
            print("❌ Arquivo env.example não encontrado")
        return False
    return True

def start_server():
    """Inicia o servidor"""
    print("🚀 Iniciando ClimateGuardian...")
    print("🌐 URL: http://localhost:8000")
    print("🌤️ Frontend: http://localhost:8000/frontend")
    print("📚 API Docs: http://localhost:8000/docs")
    print("💚 Health: http://localhost:8000/health")
    print("\n⏹️  Pressione Ctrl+C para parar")
    
    try:
        # Aguardar um pouco para o servidor inicializar
        time.sleep(2)
        
        # Abrir navegador automaticamente
        print("🌐 Abrindo navegador...")
        webbrowser.open("http://localhost:8000")
        
        # Iniciar servidor
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "backend.main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000",
            "--reload"
        ])
        
    except KeyboardInterrupt:
        print("\n🛑 Servidor parado pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro ao iniciar servidor: {e}")

def main():
    """Função principal"""
    print("🌍 ClimateGuardian - Sistema de Monitoramento Climático")
    print("=" * 60)
    
    # Verificar Python e dependências
    if not check_python():
        print("❌ Não foi possível verificar as dependências")
        return
    
    # Verificar arquivo de configuração
    check_env_file()
    
    print("\n🎯 Iniciando servidor...")
    start_server()

if __name__ == "__main__":
    main()
