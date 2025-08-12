# 🔑 Como Obter Chaves de API - ClimateGuardian

## 📋 Chaves Necessárias

Para funcionamento completo do ClimateGuardian, você precisa de:

1. **🌌 NASA API Key** (Gratuita)
2. **🌤️ OpenWeatherMap API Key** (Gratuita)

---

## 🚀 NASA API Key

### 1. Acessar o Site
- Vá para: [https://api.nasa.gov/](https://api.nasa.gov/)
- Clique em **"Get Started"**

### 2. Preencher Formulário
```
First Name: [Seu nome]
Last Name: [Seu sobrenome]
Email: [Seu email]
```

### 3. Obter a Chave
- Após preencher, você receberá uma chave
- **Exemplo**: `DEMO_KEY` (para testes) ou `abc123def456...`
- A chave é enviada por email

### 4. Usar a Chave
```env
NASA_API_KEY=abc123def456...
```

---

## 🌤️ OpenWeatherMap API Key

### 1. Criar Conta
- Acesse: [https://openweathermap.org/](https://openweathermap.org/)
- Clique em **"Sign Up"**
- Preencha: nome, email, senha

### 2. Fazer Login
- Use suas credenciais
- Acesse seu perfil

### 3. Obter Chave
- Vá em **"My API Keys"**
- Clique em **"Generate"** se não tiver uma
- Copie a chave gerada

### 4. Usar a Chave
```env
OPENWEATHERMAP_API_KEY=xyz789abc123...
```

---

## 🔧 Configuração Local

### 1. Criar Arquivo .env
```bash
# Windows
copy env.example .env

# macOS/Linux
cp env.example .env
```

### 2. Editar .env
```env
# API Keys
NASA_API_KEY=sua_chave_nasa_aqui
OPENWEATHERMAP_API_KEY=sua_chave_openweathermap_aqui

# Configurações
DEBUG=true
HOST=0.0.0.0
PORT=8000
```

---

## 🌐 Configuração no Render

### 1. No Dashboard do Render
- Vá em **"Environment"**
- Clique em **"Add Environment Variable"**

### 2. Adicionar Variáveis
```
Key: NASA_API_KEY
Value: sua_chave_nasa

Key: OPENWEATHERMAP_API_KEY  
Value: sua_chave_openweathermap
```

---

## 🧪 Testar as Chaves

### 1. NASA API
```bash
curl "https://api.nasa.gov/planetary/apod?api_key=SUA_CHAVE"
```

### 2. OpenWeatherMap
```bash
curl "https://api.openweathermap.org/data/2.5/weather?q=Sao%20Paulo&appid=SUA_CHAVE"
```

---

## 🚨 Problemas Comuns

### Chave NASA não funciona
- ✅ Verifique se copiou corretamente
- ✅ Aguarde alguns minutos após criação
- ✅ Use `DEMO_KEY` para testes

### Chave OpenWeatherMap não funciona
- ✅ Confirme se fez login
- ✅ Verifique se a conta está ativa
- ✅ Aguarde até 2 horas após criação

### Erro de Rate Limit
- ✅ NASA: 1000 requests/dia (gratuito)
- ✅ OpenWeatherMap: 60 requests/min (gratuito)

---

## 💡 Dicas Importantes

### 🔒 Segurança
- ❌ **NUNCA** compartilhe suas chaves
- ❌ **NUNCA** commite no GitHub
- ✅ Use sempre variáveis de ambiente
- ✅ Use `.env` para desenvolvimento local

### 📊 Limites Gratuitos
- **NASA**: 1000 requests/dia
- **OpenWeatherMap**: 60 requests/min
- **Suficiente** para desenvolvimento e testes

### 🚀 Para Produção
- Considere planos pagos se necessário
- Implemente cache para reduzir requests
- Monitore uso das APIs

---

## 🎯 Próximos Passos

1. ✅ Obter chaves de API
2. ✅ Configurar arquivo .env
3. ✅ Testar localmente
4. ✅ Fazer deploy no Render
5. ✅ Configurar variáveis no Render

---

## 📞 Suporte

### NASA API
- [Documentação](https://api.nasa.gov/)
- [Status](https://status.nasa.gov/)

### OpenWeatherMap
- [Documentação](https://openweathermap.org/api)
- [Suporte](https://openweathermap.org/support)

### ClimateGuardian
- Abra uma issue no GitHub
- Consulte o README.md

---

**🎉 Com as chaves configuradas, seu ClimateGuardian funcionará perfeitamente!**
