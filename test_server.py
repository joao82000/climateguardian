#!/usr/bin/env python3
"""
Script de teste para verificar se o ClimateGuardian está funcionando
"""

import requests
import time
import sys

def test_server():
    """Testa se o servidor está rodando"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testando ClimateGuardian...")
    
    # Teste 1: Health check
    try:
        print("1. Testando health check...")
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("   ✅ Health check funcionando")
            data = response.json()
            print(f"   📊 Status: {data.get('status')}")
            print(f"   🚀 Versão: {data.get('version')}")
        else:
            print(f"   ❌ Health check falhou: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Erro de conexão: {e}")
        return False
    
    # Teste 2: Página inicial
    try:
        print("2. Testando página inicial...")
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("   ✅ Página inicial funcionando")
        else:
            print(f"   ❌ Página inicial falhou: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Erro de conexão: {e}")
    
    # Teste 3: Frontend
    try:
        print("3. Testando frontend...")
        response = requests.get(f"{base_url}/frontend", timeout=5)
        if response.status_code == 200:
            print("   ✅ Frontend funcionando")
        else:
            print(f"   ❌ Frontend falhou: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Erro de conexão: {e}")
    
    # Teste 4: API docs
    try:
        print("4. Testando documentação da API...")
        response = requests.get(f"{base_url}/docs", timeout=5)
        if response.status_code == 200:
            print("   ✅ API docs funcionando")
        else:
            print(f"   ❌ API docs falhou: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Erro de conexão: {e}")
    
    print("\n🎉 Teste concluído!")
    return True

def main():
    """Função principal"""
    print("🌍 ClimateGuardian - Teste de Servidor")
    print("=" * 50)
    
    # Aguardar um pouco para o servidor inicializar
    print("⏳ Aguardando servidor inicializar...")
    time.sleep(3)
    
    if test_server():
        print("\n✅ Servidor funcionando perfeitamente!")
        print("🌐 Acesse: http://localhost:8000")
        print("🌤️ Frontend: http://localhost:8000/frontend")
        print("📚 API Docs: http://localhost:8000/docs")
    else:
        print("\n❌ Servidor não está funcionando")
        print("💡 Verifique se executou: python -m backend.main")
        sys.exit(1)

if __name__ == "__main__":
    main()
