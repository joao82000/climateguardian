# 🚀 Deploy Rápido - ClimateGuardian

## ⚡ Deploy em 5 minutos no Render.com

### 1. 📝 Pré-requisitos
- ✅ Conta no GitHub com o projeto
- ✅ Conta no Render.com
- ✅ Chaves de API (NASA + OpenWeatherMap)

### 2. 🔗 Conectar ao Render
1. Acesse [render.com](https://render.com)
2. Clique em "New +" → "Web Service"
3. Conecte seu repositório GitHub
4. Selecione `nasa-space-apps-challenge`

### 3. ⚙️ Configuração Rápida
```
Name: climateguardian
Environment: Python 3
Build Command: pip install -r requirements.txt
Start Command: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

### 4. 🔑 Variáveis de Ambiente
```
NASA_API_KEY=sua_chave_nasa
OPENWEATHERMAP_API_KEY=sua_chave_openweathermap
DEBUG=false
```

### 5. 🚀 Deploy
- Clique em "Create Web Service"
- Aguarde 2-3 minutos
- ✅ Pronto! URL: `https://climateguardian.onrender.com`

## 🎯 URLs Após Deploy
- **App**: `/frontend`
- **API Docs**: `/docs`
- **Health**: `/health`

## 🆘 Problemas Comuns
- **Build failed**: Verifique `requirements.txt`
- **Port error**: Use `$PORT` no start command
- **API error**: Confirme chaves de API

---
**💡 Dica**: O Render é gratuito e faz deploy automático a cada push!
