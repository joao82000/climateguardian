# 🌍 ClimateGuardian

Sistema de monitoramento climático avançado em tempo real, desenvolvido para o NASA Space Apps Challenge. O ClimateGuardian combina dados da NASA com informações meteorológicas para fornecer uma visão abrangente das condições climáticas.

## ✨ Funcionalidades

- **🌤️ Monitoramento em Tempo Real**: Dados meteorológicos atualizados a cada 5 minutos
- **🛰️ Dados NASA**: Integração com GPM (Global Precipitation Measurement) e MODIS
- **🗺️ Visualização Geográfica**: Mapas interativos com múltiplas camadas
- **📊 Gráficos Avançados**: Histórico de temperatura e precipitação
- **🚨 Sistema de Alertas**: Notificações sobre condições climáticas adversas
- **📱 Interface Responsiva**: Design moderno e adaptável a todos os dispositivos
- **🌍 Modo Offline**: Funciona mesmo sem conexão com APIs externas

## 🚀 Tecnologias

- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Mapas**: Leaflet.js
- **Gráficos**: Chart.js
- **APIs**: NASA GPM, NASA MODIS, OpenWeatherMap
- **Deploy**: Render.com

## 📋 Pré-requisitos

- Python 3.8+
- Chaves de API para:
  - [NASA API](https://api.nasa.gov/)
  - [OpenWeatherMap](https://openweathermap.org/api)

## 🛠️ Instalação Local

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd nasa-space-apps-challenge
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente
```bash
cp env.example .env
# Edite o arquivo .env com suas chaves de API
```

### 4. Execute o servidor
```bash
python -m backend.main
```

### 5. Acesse a aplicação
Abra seu navegador e acesse: `http://localhost:8000`

## 🌐 Deploy no Render.com

### 1. Conecte seu repositório
- Faça login no [Render.com](https://render.com)
- Clique em "New +" e selecione "Web Service"
- Conecte seu repositório GitHub

### 2. Configure o serviço
- **Name**: `climateguardian`
- **Environment**: `Python`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

### 3. Configure as variáveis de ambiente
- `NASA_API_KEY`: Sua chave da API da NASA
- `OPENWEATHERMAP_API_KEY`: Sua chave da OpenWeatherMap
- `DEBUG`: `false`

### 4. Deploy
Clique em "Create Web Service" e aguarde o deploy.

## 🔑 Obtenção de Chaves de API

### NASA API
1. Acesse [api.nasa.gov](https://api.nasa.gov/)
2. Clique em "Get Started"
3. Preencha o formulário
4. Copie sua chave de API

### OpenWeatherMap
1. Acesse [openweathermap.org](https://openweathermap.org/)
2. Clique em "Sign Up"
3. Crie uma conta gratuita
4. Acesse "My API Keys" no seu perfil

## 📁 Estrutura do Projeto

```
nasa-space-apps-challenge/
├── backend/                 # Backend FastAPI
│   ├── api/                # Endpoints da API
│   ├── services/           # Serviços externos
│   ├── templates/          # Templates HTML
│   └── main.py            # Aplicação principal
├── frontend/               # Frontend estático
│   ├── index.html         # Página principal
│   ├── app.js             # Lógica da aplicação
│   ├── styles.css         # Estilos CSS
│   └── logo.svg           # Logo da aplicação
├── tests/                  # Testes automatizados
├── requirements.txt        # Dependências Python
├── render.yaml            # Configuração Render
└── README.md              # Este arquivo
```

## 🧪 Testes

Execute os testes automatizados:

```bash
pytest tests/
```

## 📱 Uso

### Modo Online
- A aplicação detecta automaticamente sua localização
- Dados reais da NASA e OpenWeatherMap
- Funcionalidades completas disponíveis

### Modo Offline
- Dados simulados para demonstração
- Funcionalidades básicas disponíveis
- Ideal para apresentações e testes

## 🔧 Configuração Avançada

### Personalização de Estilos
Edite `frontend/styles.css` para personalizar a aparência.

### Adição de Novas APIs
Crie novos serviços em `backend/services/` e endpoints em `backend/api/`.

### Configuração de Cache
Ajuste as configurações de cache no arquivo `.env`.

## 🐛 Solução de Problemas

### Erro de CORS
- Verifique se o middleware CORS está configurado corretamente
- Confirme as origens permitidas

### APIs não funcionando
- Verifique se as chaves de API estão corretas
- Confirme se as APIs estão ativas
- Verifique os logs do servidor

### Frontend não carrega
- Verifique se os arquivos estáticos estão sendo servidos
- Confirme se o caminho do frontend está correto

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto foi desenvolvido para o NASA Space Apps Challenge e está sob a licença MIT.

## 🙏 Agradecimentos

- [NASA](https://www.nasa.gov/) por fornecer dados climáticos
- [OpenWeatherMap](https://openweathermap.org/) por dados meteorológicos
- [FastAPI](https://fastapi.tiangolo.com/) pela excelente framework
- [Render.com](https://render.com/) pelo hosting gratuito

## 📞 Suporte

Para suporte ou dúvidas:
- Abra uma [Issue](../../issues) no GitHub
- Entre em contato com a equipe de desenvolvimento

---

**Desenvolvido com ❤️ para o NASA Space Apps Challenge 2024**
