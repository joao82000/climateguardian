# 🚀 Como Executar o ClimateGuardian Localmente

## 📋 Pré-requisitos

- ✅ Python 3.8 ou superior
- ✅ pip (gerenciador de pacotes Python)
- ✅ Navegador web moderno
- ✅ Conexão com internet (para APIs)

## 🛠️ Instalação

### 1. Clone o Repositório
```bash
git clone <url-do-repositorio>
cd nasa-space-apps-challenge
```

### 2. Criar Ambiente Virtual (Recomendado)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente
```bash
# Windows
copy env.example .env

# macOS/Linux
cp env.example .env
```

Edite o arquivo `.env` com suas chaves de API:
```env
NASA_API_KEY=sua_chave_nasa_aqui
OPENWEATHERMAP_API_KEY=sua_chave_openweathermap_aqui
DEBUG=true
HOST=0.0.0.0
PORT=8000
```

## 🚀 Executar a Aplicação

### Opção 1: Executar Diretamente
```bash
python -m backend.main
```

### Opção 2: Usar Uvicorn
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Opção 3: Script de Execução
```bash
python run_example.py
```

## 🌐 Acessar a Aplicação

Após executar, acesse no navegador:

- **🏠 Página Inicial**: http://localhost:8000
- **🌤️ Aplicação**: http://localhost:8000/frontend
- **📚 API Docs**: http://localhost:8000/docs
- **🏥 Health Check**: http://localhost:8000/health

## 🧪 Testar Funcionalidades

### 1. Testar APIs
```bash
# Health check
curl http://localhost:8000/health

# Weather API
curl "http://localhost:8000/api/weather?lat=-23.5505&lon=-46.6333"

# Geocoding
curl "http://localhost:8000/api/geocode?city=São Paulo"
```

### 2. Testar Frontend
- Acesse http://localhost:8000/frontend
- Digite uma cidade (ex: "São Paulo")
- Verifique se os dados carregam
- Teste o mapa e gráficos

## 🔧 Configurações Avançadas

### Modo Debug
```env
DEBUG=true
```

### Porta Personalizada
```env
PORT=8080
```

### Host Personalizado
```env
HOST=127.0.0.1
```

## 🐛 Solução de Problemas

### Erro: "Module not found"
```bash
# Reinstalar dependências
pip install -r requirements.txt

# Verificar ambiente virtual
pip list
```

### Erro: "Port already in use"
```bash
# Mudar porta no .env
PORT=8080

# Ou matar processo na porta 8000
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:8000 | xargs kill -9
```

### Erro: "Permission denied"
```bash
# Windows: Executar como administrador
# macOS/Linux: Usar sudo se necessário
sudo python -m backend.main
```

### APIs não funcionando
- ✅ Verifique se as chaves estão corretas
- ✅ Confirme se o arquivo .env está configurado
- ✅ Teste as APIs individualmente
- ✅ Verifique logs do servidor

## 📱 Funcionalidades Disponíveis

### Modo Online (com APIs)
- 🌤️ Dados meteorológicos reais
- 🛰️ Dados da NASA
- 🗺️ Geocodificação
- 📊 Gráficos dinâmicos

### Modo Offline (sem APIs)
- 🌤️ Dados simulados
- 🗺️ Mapa básico
- 📊 Gráficos de exemplo
- 🎯 Funcionalidades básicas

## 🔄 Desenvolvimento

### Auto-reload
```bash
uvicorn backend.main:app --reload
```

### Logs Detalhados
```bash
uvicorn backend.main:app --log-level debug
```

### Testes
```bash
pytest tests/
```

## 📊 Monitoramento

### Logs do Servidor
- Console onde executou o comando
- Logs de erro e debug
- Requisições HTTP

### Métricas
- Tempo de resposta
- Status das APIs
- Erros e exceções

## 🚀 Próximos Passos

1. ✅ Aplicação rodando localmente
2. ✅ APIs funcionando
3. ✅ Frontend carregando
4. 🚀 Fazer deploy online
5. 🌍 Compartilhar com o mundo

## 📞 Suporte

### Problemas Locais
- Verifique logs do servidor
- Confirme configurações
- Teste APIs individualmente

### Problemas de API
- Consulte documentação das APIs
- Verifique limites de uso
- Confirme chaves válidas

### Problemas Gerais
- Abra uma issue no GitHub
- Consulte o README.md
- Verifique arquivos de configuração

---

**🎉 Com essas instruções, seu ClimateGuardian estará rodando perfeitamente no seu computador!**

**💡 Dica**: Use o modo debug durante desenvolvimento para ver logs detalhados!
