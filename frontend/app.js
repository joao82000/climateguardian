/**
 * ClimateGuardian - Frontend Principal
 * Sistema de monitoramento climático avançado com design elegante
 */
class ClimateGuardian {
    constructor() {
        this.currentLocation = null;
        this.currentWeather = null;
        this.currentUnits = 'metric';
        this.map = null;
        this.temperatureChart = null;
        this.precipitationChart = null;
        this.autoRefreshInterval = null;
        this.lastUpdate = null;
        this.isBackendAvailable = false;
        
        // Elementos DOM
        this.elements = {};
        
        // Inicializar
        this.init();
    }

    async init() {
        try {
            this.setupElements();
            this.setupEventListeners();
            this.initializeMap();
            this.setupCharts();
            
            // Carregar dados simulados imediatamente (sem esperar APIs)
            this.showOfflineMode();
            
            // Verificar backend em background (não bloqueia a interface)
            this.checkBackendHealthBackground();
            
            this.updateStatusBar();
        } catch (error) {
            console.error('Erro na inicialização:', error);
            this.showOfflineMode();
        }
    }

    async checkBackendHealthBackground() {
        // Verificar backend em background sem bloquear a interface
        setTimeout(async () => {
            try {
                const response = await fetch('/health', { 
                    method: 'GET',
                    timeout: 3000  // Timeout mais agressivo
                });
                if (response.ok) {
                    this.isBackendAvailable = true;
                    console.log('✅ Backend disponível');
                    this.elements.connectionStatus.textContent = 'Conectado';
                    this.elements.connectionStatus.style.color = '#10b981';
                    this.elements.dataSource.textContent = 'Dados Reais';
                } else {
                    this.isBackendAvailable = false;
                    console.log('❌ Backend não disponível');
                }
            } catch (error) {
                console.log('❌ Backend não disponível (erro de conexão)');
                this.isBackendAvailable = false;
            }
        }, 1000); // Verificar após 1 segundo
    }

    showOfflineMode() {
        // Mostrar dashboard imediatamente
        this.elements.weatherDashboard.style.display = 'block';
        
        // Usar localização padrão (São Paulo)
        this.currentLocation = { lat: -23.5505, lon: -46.6333 };
        
        // Carregar dados simulados de forma otimizada
        this.loadDemoDataFast();
        
        // Atualizar status
        this.elements.connectionStatus.textContent = 'Carregando...';
        this.elements.connectionStatus.style.color = '#f59e0b';
        this.elements.dataSource.textContent = 'Dados Simulados';
    }

    loadDemoDataFast() {
        // Dados simulados otimizados para carregamento rápido
        const demoWeather = {
            current: {
                temp: 22,
                feels_like: 24,
                humidity: 65,
                wind_speed: 12,
                visibility: 10000,
                weather: [{ main: 'Clouds', description: 'nublado' }],
                pressure: 1013,
                uvi: 5,
                clouds: 40
            },
            location: 'São Paulo, SP',
            air_quality: {
                aqi: 45,
                pm2_5: 12,
                pm10: 25,
                o3: 35
            },
            forecast: this.generateDemoForecastFast()
        };

        const demoNasa = {
            precipitation: 0.5,
            surface_temperature: 22.5,
            vegetation_index: 0.75
        };

        this.currentWeather = demoWeather;
        
        // Atualizar interface de forma otimizada
        this.updateDisplayFast(demoWeather, demoNasa);
        this.updateChartsFast();
        this.updateForecastFast();
        this.updateAdvancedStatsFast(demoWeather);
        this.updateAlerts([]);
        this.updateRiskLevel('Baixo');
        
        // Atualizar timestamp
        this.lastUpdate = new Date();
        this.updateStatusBar();
    }

    generateDemoForecastFast() {
        // Gerar previsão mais rápida (menos dados)
        const forecast = [];
        const now = new Date();
        
        for (let i = 1; i <= 24; i++) { // Reduzido de 40 para 24
            const time = new Date(now.getTime() + i * 3 * 60 * 60 * 1000);
            forecast.push({
                dt: Math.floor(time.getTime() / 1000),
                temp: 20 + Math.random() * 10,
                weather: [{ main: ['Clear', 'Clouds', 'Rain'][Math.floor(Math.random() * 3)] }]
            });
        }
        
        return forecast;
    }

    loadDemoData() {
        // Dados simulados para demonstração
        const demoWeather = {
            current: {
                temp: 22,
                feels_like: 24,
                humidity: 65,
                wind_speed: 12,
                visibility: 10000,
                weather: [{ main: 'Clouds', description: 'nublado' }],
                pressure: 1013,
                uvi: 5,
                clouds: 40
            },
            location: 'São Paulo, SP',
            air_quality: {
                aqi: 45,
                pm2_5: 12,
                pm10: 25,
                o3: 35
            },
            forecast: this.generateDemoForecast()
        };

        const demoNasa = {
            precipitation: 0.5,
            surface_temperature: 22.5,
            vegetation_index: 0.75
        };

        this.currentWeather = demoWeather;
        this.updateDisplay(demoWeather, demoNasa);
        this.updateCharts();
        this.updateForecast();
        this.updateAdvancedStats(demoWeather);
        this.updateAlerts([]);
        this.updateRiskLevel('Baixo');
        
        // Atualizar timestamp
        this.lastUpdate = new Date();
        this.updateStatusBar();
    }

    generateDemoForecast() {
        const forecast = [];
        const now = new Date();
        
        for (let i = 1; i <= 40; i++) {
            const time = new Date(now.getTime() + i * 3 * 60 * 60 * 1000); // 3 horas
            forecast.push({
                dt: Math.floor(time.getTime() / 1000),
                temp: 20 + Math.random() * 10,
                weather: [{ main: ['Clear', 'Clouds', 'Rain'][Math.floor(Math.random() * 3)] }]
            });
        }
        
        return forecast;
    }

    getDemoWeatherData() {
        return {
            current: {
                temp: 22,
                feels_like: 24,
                humidity: 65,
                wind_speed: 12,
                visibility: 10000,
                weather: [{ main: 'Clouds', description: 'nublado' }],
                pressure: 1013,
                uvi: 5,
                clouds: 40
            },
            location: 'São Paulo, SP',
            air_quality: {
                aqi: 45,
                pm2_5: 12,
                pm10: 25,
                o3: 35
            },
            forecast: this.generateDemoForecast()
        };
    }

    getDemoNasaData() {
        return {
            precipitation: 0.5,
            surface_temperature: 22.5,
            vegetation_index: 0.75
        };
    }

    showInfoMessage(message) {
        // Criar e mostrar mensagem informativa
        const infoDiv = document.createElement('div');
        infoDiv.className = 'info-message';
        infoDiv.innerHTML = `
            <div class="info-content">
                <i class="fas fa-info-circle"></i>
                <span>${message}</span>
                <button class="info-close">&times;</button>
            </div>
        `;
        
        document.body.appendChild(infoDiv);
        
        // Auto-remover após 5 segundos
        setTimeout(() => {
            if (infoDiv.parentNode) {
                infoDiv.parentNode.removeChild(infoDiv);
            }
        }, 5000);
        
        // Botão de fechar
        infoDiv.querySelector('.info-close').addEventListener('click', () => {
            if (infoDiv.parentNode) {
                infoDiv.parentNode.removeChild(infoDiv);
            }
        });
    }

    setupElements() {
        // Elementos principais
        this.elements = {
            citySearch: document.getElementById('citySearch'),
            searchBtn: document.getElementById('searchBtn'),
            weatherDashboard: document.getElementById('weatherDashboard'),
            refreshBtn: document.getElementById('refreshBtn'),
            exportBtn: document.getElementById('exportBtn'),
            loadingOverlay: document.getElementById('loadingOverlay'),
            errorModal: document.getElementById('errorModal'),
            errorMessage: document.getElementById('errorMessage'),
            closeErrorModal: document.getElementById('closeErrorModal'),
            retryBtn: document.getElementById('retryBtn'),
            
            // Status bar
            lastUpdate: document.getElementById('lastUpdate'),
            connectionStatus: document.getElementById('connectionStatus'),
            dataSource: document.getElementById('dataSource'),
            
            // Weather data
            currentLocation: document.getElementById('currentLocation'),
            currentTemp: document.getElementById('currentTemp'),
            weatherIcon: document.getElementById('weatherIcon'),
            feelsLike: document.getElementById('feelsLike'),
            humidity: document.getElementById('humidity'),
            windSpeed: document.getElementById('windSpeed'),
            visibility: document.getElementById('visibility'),
            
            // Alerts
            riskLevel: document.getElementById('riskLevel'),
            alertsList: document.getElementById('alertsList'),
            
            // Air quality
            airQualityIndex: document.getElementById('airQualityIndex'),
            pm25: document.getElementById('pm25'),
            pm10: document.getElementById('pm10'),
            ozone: document.getElementById('ozone'),
            
            // NASA data
            nasaPrecipitation: document.getElementById('nasaPrecipitation'),
            nasaTemperature: document.getElementById('nasaTemperature'),
            nasaVegetation: document.getElementById('nasaVegetation'),
            
            // Advanced stats
            riskIndex: document.getElementById('riskIndex'),
            pressure: document.getElementById('pressure'),
            uvIndex: document.getElementById('uvIndex'),
            cloudCover: document.getElementById('cloudCover'),
            
            // Charts
            temperatureChart: document.getElementById('temperatureChart'),
            precipitationChart: document.getElementById('precipitationChart'),
            
            // Forecast
            forecastContainer: document.getElementById('forecastContainer'),
            
            // Map
            map: document.getElementById('map'),
            mapCoordinates: document.getElementById('mapCoordinates'),
            
            // Unit toggles
            unitBtns: document.querySelectorAll('.unit-btn'),
            
            // Chart period controls
            chartPeriods: document.querySelectorAll('.chart-period'),
            
            // Map controls
            mapBtns: document.querySelectorAll('.map-btn')
        };
    }

    setupEventListeners() {
        // Busca de cidade
        this.elements.searchBtn.addEventListener('click', () => this.searchCity());
        this.elements.citySearch.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.searchCity();
        });

        // Botões principais
        this.elements.refreshBtn.addEventListener('click', () => this.refreshData());
        this.elements.exportBtn.addEventListener('click', () => this.exportPDF());

        // Modal de erro
        this.elements.closeErrorModal.addEventListener('click', () => this.hideError());
        this.elements.retryBtn.addEventListener('click', () => this.retryOperation());

        // Toggle de unidades
        this.elements.unitBtns.forEach(btn => {
            btn.addEventListener('click', () => this.toggleUnits(btn.dataset.unit));
        });

        // Controles de gráficos
        this.elements.chartPeriods.forEach(btn => {
            btn.addEventListener('click', () => this.changeChartPeriod(btn.dataset.period));
        });

        // Controles do mapa
        this.elements.mapBtns.forEach(btn => {
            btn.addEventListener('click', () => this.changeMapType(btn.id));
        });

        // Atualização automática
        document.addEventListener('visibilitychange', () => {
            if (document.hidden) {
                this.pauseAutoRefresh();
            } else {
                this.resumeAutoRefresh();
            }
        });
    }

    initializeMap() {
        if (!this.elements.map) return;

        try {
            // Inicializar mapa com coordenadas padrão (São Paulo)
            this.map = L.map('map', {
                zoomControl: false, // Desabilitar controles para carregamento mais rápido
                attributionControl: false
            }).setView([-23.5505, -46.6333], 10);

            // Adicionar apenas a camada padrão inicialmente
            this.mapLayers = {
                standard: L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                    attribution: '© OpenStreetMap contributors'
                })
            };

            // Adicionar camada padrão
            this.mapLayers.standard.addTo(this.map);

            // Adicionar marcador simples
            this.mapMarker = L.marker([-23.5505, -46.6333]).addTo(this.map);
            
            // Adicionar popup ao marcador
            this.mapMarker.bindPopup('São Paulo, SP').openPopup();

            // Evento de clique no mapa (desabilitado inicialmente para performance)
            // this.map.on('click', (e) => {
            //     this.reverseGeocode(e.latlng.lat, e.latlng.lng);
            // });

            console.log('🗺️ Mapa inicializado com sucesso');
        } catch (error) {
            console.error('❌ Erro ao inicializar mapa:', error);
        }
    }

    setupCharts() {
        try {
            // Configuração do gráfico de temperatura (otimizada)
            if (this.elements.temperatureChart) {
                this.temperatureChart = new Chart(this.elements.temperatureChart, {
                    type: 'line',
                    data: {
                        labels: [],
                        datasets: [{
                            label: 'Temperatura (°C)',
                            data: [],
                            borderColor: '#d4af37',
                            backgroundColor: 'rgba(212, 175, 55, 0.1)',
                            borderWidth: 2,
                            fill: false, // Desabilitar preenchimento para performance
                            tension: 0.1 // Reduzir tensão para performance
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        animation: {
                            duration: 0 // Desabilitar animações para carregamento mais rápido
                        },
                        plugins: {
                            legend: {
                                display: false // Ocultar legenda para performance
                            }
                        },
                        scales: {
                            x: {
                                display: false // Ocultar eixo X para performance
                            },
                            y: {
                                display: false // Ocultar eixo Y para performance
                            }
                        }
                    }
                });
            }

            // Configuração do gráfico de precipitação (otimizada)
            if (this.elements.precipitationChart) {
                this.precipitationChart = new Chart(this.elements.precipitationChart, {
                    type: 'bar',
                    data: {
                        labels: [],
                        datasets: [{
                            label: 'Precipitação (mm)',
                            data: [],
                            backgroundColor: 'rgba(30, 58, 138, 0.8)',
                            borderColor: '#1e3a8a',
                            borderWidth: 0
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        animation: {
                            duration: 0 // Desabilitar animações para carregamento mais rápido
                        },
                        plugins: {
                            legend: {
                                display: false // Ocultar legenda para performance
                            }
                        },
                        scales: {
                            x: {
                                display: false // Ocultar eixo X para performance
                            },
                            y: {
                                display: false // Ocultar eixo Y para performance
                            }
                        }
                    }
                });
            }
            
            console.log('📊 Gráficos configurados com sucesso');
        } catch (error) {
            console.error('❌ Erro ao configurar gráficos:', error);
        }
    }

    async getUserLocation() {
        try {
            if (navigator.geolocation && this.isBackendAvailable) {
                const position = await new Promise((resolve, reject) => {
                    navigator.geolocation.getCurrentPosition(resolve, reject, {
                        enableHighAccuracy: true,
                        timeout: 10000,
                        maximumAge: 60000
                    });
                });

                const { latitude, longitude } = position.coords;
                this.currentLocation = { lat: latitude, lon: longitude };
                
                // Atualizar mapa
                this.updateMap();
                
                // Buscar dados climáticos
                await this.fetchWeatherData();
                
                // Buscar dados de alertas
                await this.fetchAlerts();
                
                // Buscar avaliação de risco
                await this.fetchRiskAssessment();
                
                // Mostrar dashboard
                this.elements.weatherDashboard.style.display = 'block';
                
            } else {
                throw new Error('Geolocalização não suportada ou modo offline');
            }
        } catch (error) {
            console.error('Erro ao obter localização:', error);
            // Usar localização padrão (São Paulo)
            this.currentLocation = { lat: -23.5505, lon: -46.6333 };
            await this.fetchWeatherData();
            this.elements.weatherDashboard.style.display = 'block';
        }
    }

    async searchCity() {
        const cityName = this.elements.citySearch.value.trim();
        if (!cityName) return;

        // Verificar cache primeiro
        const cacheKey = `city_${cityName.toLowerCase()}`;
        const cachedData = this.getFromCache(cacheKey);
        
        if (cachedData && (Date.now() - cachedData.timestamp) < 300000) { // 5 minutos
            console.log('📦 Usando dados do cache para:', cityName);
            this.currentLocation = cachedData.location;
            this.updateMap();
            this.updateLocationInfo(cachedData.cityInfo);
            this.elements.weatherDashboard.style.display = 'block';
            
            // Carregar dados do cache se disponíveis
            if (cachedData.weatherData) {
                this.currentWeather = cachedData.weatherData;
                this.updateDisplay(cachedData.weatherData, cachedData.nasaData || {});
                this.updateCharts();
                this.updateForecast();
                this.updateAdvancedStats(cachedData.weatherData);
            }
            return;
        }

        if (!this.isBackendAvailable) {
            console.warn('Modo offline, simulando busca de cidade');
            this.showInfoMessage('Modo offline: usando localização padrão');
            
            // Simular busca bem-sucedida
            this.currentLocation = { lat: -23.5505, lon: -46.6333 };
            this.updateMap();
            this.loadDemoData();
            this.elements.weatherDashboard.style.display = 'block';
            
            // Atualizar informações de localização
            this.updateLocationInfo({ display_name: cityName + ', SP (Simulado)' });
            return;
        }

        this.showLoading();
        
        try {
            // 1. Buscar geocodificação (mais rápida)
            const geocodeResponse = await fetch(`/api/geocode?city=${encodeURIComponent(cityName)}`);
            
            if (!geocodeResponse.ok) {
                throw new Error('Erro na resposta da API de geocodificação');
            }
            
            const geocodeData = await geocodeResponse.json();

            if (geocodeData.results && geocodeData.results.length > 0) {
                const city = geocodeData.results[0];
                this.currentLocation = {
                    lat: parseFloat(city.coordinates.lat),
                    lon: parseFloat(city.coordinates.lon)
                };

                // Atualizar mapa imediatamente
                this.updateMap();
                this.updateLocationInfo(city);
                this.elements.weatherDashboard.style.display = 'block';
                
                // Mostrar dados básicos primeiro
                this.showInfoMessage(`📍 ${city.display_name} encontrada! Carregando dados climáticos...`);
                
                // 2. Buscar dados em paralelo (mais eficiente)
                const [weatherData, nasaData] = await Promise.allSettled([
                    this.fetchWeatherDataOptimized(),
                    this.fetchNasaDataOptimized()
                ]);
                
                // Processar resultados
                let finalWeatherData = {};
                let finalNasaData = {};
                
                if (weatherData.status === 'fulfilled') {
                    finalWeatherData = weatherData.value;
                    this.currentWeather = finalWeatherData;
                }
                
                if (nasaData.status === 'fulfilled') {
                    finalNasaData = nasaData.value;
                }
                
                // Atualizar interface
                this.updateDisplay(finalWeatherData, finalNasaData);
                this.updateCharts();
                this.updateForecast();
                this.updateAdvancedStats(finalWeatherData);
                
                // Salvar no cache
                this.saveToCache(cacheKey, {
                    location: this.currentLocation,
                    cityInfo: city,
                    weatherData: finalWeatherData,
                    nasaData: finalNasaData,
                    timestamp: Date.now()
                });
                
                this.showInfoMessage(`✅ Dados carregados para ${city.display_name}`);
                
            } else {
                this.showError('Cidade não encontrada');
            }
        } catch (error) {
            console.error('Erro na busca:', error);
            this.showError('Erro ao buscar cidade. Tente novamente.');
        } finally {
            this.hideLoading();
        }
    }

    async fetchWeatherDataOptimized() {
        if (!this.currentLocation) return {};

        if (!this.isBackendAvailable) {
            console.log('Modo offline, usando dados simulados');
            return this.getDemoWeatherData();
        }

        try {
            const response = await fetch(`/api/weather?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}&units=${this.currentUnits}`);
            
            if (!response.ok) {
                throw new Error('Erro na resposta da API de clima');
            }

            const weatherData = await response.json();
            
            // Atualizar timestamp
            this.lastUpdate = new Date();
            this.updateStatusBar();
            
            return weatherData;
            
        } catch (error) {
            console.error('Erro ao buscar dados climáticos:', error);
            return this.getDemoWeatherData();
        }
    }

    async fetchNasaDataOptimized() {
        if (!this.currentLocation) return {};

        if (!this.isBackendAvailable) {
            console.log('Modo offline, usando dados simulados da NASA');
            return this.getDemoNasaData();
        }

        try {
            const response = await fetch(`/api/satellite?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}`);
            
            if (!response.ok) {
                throw new Error('Erro na resposta da API NASA');
            }

            const nasaData = await response.json();
            return nasaData;
            
        } catch (error) {
            console.error('Erro ao buscar dados NASA:', error);
            return this.getDemoNasaData();
        }
    }

    async fetchWeatherData() {
        if (!this.currentLocation) return;

        if (!this.isBackendAvailable) {
            console.log('Modo offline, usando dados simulados');
            this.loadDemoData();
            return;
        }

        try {
            const [weatherResponse, nasaResponse] = await Promise.all([
                fetch(`/api/weather?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}&units=${this.currentUnits}`),
                fetch(`/api/satellite?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}`)
            ]);

            if (!weatherResponse.ok || !nasaResponse.ok) {
                throw new Error('Erro na resposta da API');
            }

            const weatherData = await weatherResponse.json();
            const nasaData = await response.json();

            this.currentWeather = weatherData;
            this.updateDisplay(weatherData, nasaData);
            this.updateCharts();
            this.updateForecast();
            this.updateAdvancedStats(weatherData);
            
            // Atualizar timestamp
            this.lastUpdate = new Date();
            this.updateStatusBar();
            
        } catch (error) {
            console.error('Erro ao buscar dados climáticos:', error);
            console.log('Falling back para dados simulados');
            this.loadDemoData();
        }
    }

    async fetchAlerts() {
        if (!this.currentLocation) return;

        try {
            const response = await fetch(`/api/alerts?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}`);
            const data = await response.json();
            
            this.updateAlerts(data.alerts || []);
            this.updateRiskLevel(data.risk_level || 'Baixo');
            
        } catch (error) {
            console.error('Erro ao buscar alertas:', error);
        }
    }

    async fetchRiskAssessment() {
        if (!this.currentLocation) return;

        try {
            const response = await fetch(`/api/alerts/risk-assessment?lat=${this.currentLocation.lat}&lon=${this.currentLocation.lon}`);
            const data = await response.json();
            
            this.updateRiskAssessment(data);
            
        } catch (error) {
            console.error('Erro ao buscar avaliação de risco:', error);
        }
    }

    updateDisplay(weatherData, nasaData) {
        // Atualizar informações principais
        this.updateCurrentWeather(weatherData);
        this.updateNASAData(nasaData);
        this.updateAirQuality(weatherData.air_quality);
    }

    updateDisplayFast(weatherData, nasaData) {
        // Atualização rápida sem verificações complexas
        if (weatherData.current) {
            const current = weatherData.current;
            
            // Atualizar elementos principais
            if (this.elements.currentTemp) {
                this.elements.currentTemp.textContent = Math.round(current.temp);
                if (this.elements.currentTemp.nextElementSibling) {
                    this.elements.currentTemp.nextElementSibling.textContent = '°C';
                }
            }
            
            if (this.elements.feelsLike) {
                this.elements.feelsLike.textContent = `${Math.round(current.feels_like)}°C`;
            }
            
            if (this.elements.humidity) {
                this.elements.humidity.textContent = current.humidity;
            }
            
            if (this.elements.windSpeed) {
                this.elements.windSpeed.textContent = `${Math.round(current.wind_speed)} km/h`;
            }
            
            if (this.elements.visibility) {
                this.elements.visibility.textContent = `${(current.visibility / 1000).toFixed(1)} km`;
            }
            
            if (this.elements.currentLocation) {
                this.elements.currentLocation.textContent = weatherData.location || 'São Paulo, SP';
            }
        }
        
        // Atualizar dados NASA
        if (nasaData.precipitation && this.elements.nasaPrecipitation) {
            this.elements.nasaPrecipitation.textContent = `${nasaData.precipitation.toFixed(1)} mm/h`;
        }
        
        if (nasaData.surface_temperature && this.elements.nasaTemperature) {
            this.elements.nasaTemperature.textContent = `${nasaData.surface_temperature.toFixed(1)}°C`;
        }
        
        if (nasaData.vegetation_index && this.elements.nasaVegetation) {
            this.elements.nasaVegetation.textContent = nasaData.vegetation_index.toFixed(2);
        }
    }

    updateCurrentWeather(weather) {
        if (!weather.current) return;

        const current = weather.current;
        const units = this.getTemperatureUnit();

        // Temperatura atual
        this.elements.currentTemp.textContent = Math.round(current.temp);
        this.elements.currentTemp.nextElementSibling.textContent = units;

        // Sensação térmica
        this.elements.feelsLike.textContent = `${Math.round(current.feels_like)}${units}`;

        // Umidade
        this.elements.humidity.textContent = current.humidity;

        // Vento
        const windUnit = this.getWindUnit();
        this.elements.windSpeed.textContent = `${Math.round(current.wind_speed)} ${windUnit}`;

        // Visibilidade
        this.elements.visibility.textContent = `${(current.visibility / 1000).toFixed(1)} km`;

        // Ícone do tempo
        this.updateWeatherIcon(current.weather[0]?.main || 'Clear');

        // Localização
        if (weather.location) {
            this.elements.currentLocation.textContent = weather.location;
        }
    }

    updateWeatherIcon(weatherMain) {
        const iconMap = {
            'Clear': 'fa-sun',
            'Clouds': 'fa-cloud',
            'Rain': 'fa-cloud-rain',
            'Snow': 'fa-snowflake',
            'Thunderstorm': 'fa-bolt',
            'Drizzle': 'fa-cloud-drizzle',
            'Mist': 'fa-smog',
            'Smoke': 'fa-smog',
            'Haze': 'fa-smog',
            'Dust': 'fa-smog',
            'Fog': 'fa-smog',
            'Sand': 'fa-smog',
            'Ash': 'fa-smog',
            'Squall': 'fa-wind',
            'Tornado': 'fa-wind'
        };

        const iconClass = iconMap[weatherMain] || 'fa-sun';
        this.elements.weatherIcon.className = `fas ${iconClass}`;
    }

    updateNASAData(nasaData) {
        if (nasaData.precipitation) {
            this.elements.nasaPrecipitation.textContent = `${nasaData.precipitation.toFixed(1)} mm/h`;
        }
        
        if (nasaData.surface_temperature) {
            const temp = this.currentUnits === 'imperial' 
                ? (nasaData.surface_temperature * 9/5) + 32 
                : nasaData.surface_temperature;
            const unit = this.currentUnits === 'imperial' ? '°F' : '°C';
            this.elements.nasaTemperature.textContent = `${temp.toFixed(1)}${unit}`;
        }
        
        if (nasaData.vegetation_index) {
            this.elements.nasaVegetation.textContent = nasaData.vegetation_index.toFixed(2);
        }
    }

    updateAirQuality(airQuality) {
        if (!airQuality) return;

        const aqi = airQuality.aqi || 0;
        const aqiNumber = this.elements.airQualityIndex.querySelector('.aqi-number');
        const aqiLabel = this.elements.airQualityIndex.querySelector('.aqi-label');

        aqiNumber.textContent = aqi;

        // Classificar qualidade do ar
        let label, color;
        if (aqi <= 50) {
            label = 'Boa';
            color = '#10b981';
        } else if (aqi <= 100) {
            label = 'Moderada';
            color = '#f59e0b';
        } else if (aqi <= 150) {
            label = 'Ruim';
            color = '#f97316';
        } else if (aqi <= 200) {
            label = 'Muito Ruim';
            color = '#ef4444';
        } else {
            label = 'Perigosa';
            color = '#7c2d12';
        }

        aqiLabel.textContent = label;
        aqiLabel.style.color = color;

        // Poluentes específicos
        if (airQuality.pm2_5) this.elements.pm25.textContent = airQuality.pm2_5.toFixed(1);
        if (airQuality.pm10) this.elements.pm10.textContent = airQuality.pm10.toFixed(1);
        if (airQuality.o3) this.elements.ozone.textContent = airQuality.o3.toFixed(1);
    }

    updateAlerts(alerts) {
        const alertsList = this.elements.alertsList;
        
        if (!alerts || alerts.length === 0) {
            alertsList.innerHTML = '<div class="no-alerts">Nenhum alerta ativo</div>';
            return;
        }

        alertsList.innerHTML = alerts.map(alert => `
            <div class="alert-item">
                <div class="alert-header">
                    <span class="alert-severity ${alert.severity.toLowerCase()}">${alert.severity}</span>
                    <span class="alert-time">${this.formatDate(alert.timestamp)}</span>
                </div>
                <div class="alert-message">${alert.message}</div>
                <div class="alert-recommendation">${alert.recommendation}</div>
            </div>
        `).join('');
    }

    updateRiskLevel(level) {
        this.elements.riskLevel.textContent = level;
        
        // Aplicar cor baseada no nível de risco
        const riskColors = {
            'Baixo': '#10b981',
            'Moderado': '#f59e0b',
            'Alto': '#ef4444',
            'Crítico': '#7c2d12'
        };
        
        this.elements.riskLevel.style.backgroundColor = riskColors[level] || '#d4af37';
    }

    updateRiskAssessment(data) {
        if (data.risk_score) {
            this.elements.riskIndex.textContent = data.risk_score.toFixed(1);
        }
    }

    updateAdvancedStats(weatherData) {
        if (weatherData.current) {
            const current = weatherData.current;
            
            if (current.pressure) {
                this.elements.pressure.textContent = `${current.pressure} hPa`;
            }
            
            if (current.uvi !== undefined) {
                this.elements.uvIndex.textContent = current.uvi.toFixed(1);
            }
            
            if (current.clouds) {
                this.elements.cloudCover.textContent = `${current.clouds}%`;
            }
        }
    }

    updateAdvancedStatsFast(weatherData) {
        // Atualização rápida das estatísticas avançadas
        if (this.elements.pressure) {
            this.elements.pressure.textContent = '1013 hPa';
        }
        
        if (this.elements.uvIndex) {
            this.elements.uvIndex.textContent = '5.0';
        }
        
        if (this.elements.cloudCover) {
            this.elements.cloudCover.textContent = '40%';
        }
        
        if (this.elements.riskIndex) {
            this.elements.riskIndex.textContent = '2.5';
        }
    }

    updateCharts() {
        // Simular dados históricos para os gráficos
        const hours = Array.from({length: 24}, (_, i) => `${i}:00`);
        const temperatures = Array.from({length: 24}, () => Math.random() * 20 + 10);
        const precipitation = Array.from({length: 24}, () => Math.random() * 10);

        if (this.temperatureChart) {
            this.temperatureChart.data.labels = hours;
            this.temperatureChart.data.datasets[0].data = temperatures;
            this.temperatureChart.update();
        }

        if (this.precipitationChart) {
            this.precipitationChart.data.labels = hours;
            this.precipitationChart.data.datasets[0].data = precipitation;
            this.precipitationChart.update();
        }
    }

    updateChartsFast() {
        // Atualização rápida dos gráficos com menos dados
        const hours = Array.from({length: 12}, (_, i) => `${i*2}:00`); // Apenas 12 pontos
        const temperatures = Array.from({length: 12}, () => Math.random() * 20 + 10);
        const precipitation = Array.from({length: 12}, () => Math.random() * 10);

        if (this.temperatureChart) {
            this.temperatureChart.data.labels = hours;
            this.temperatureChart.data.datasets[0].data = temperatures;
            this.temperatureChart.update('none'); // Atualização sem animação
        }

        if (this.precipitationChart) {
            this.precipitationChart.data.labels = hours;
            this.precipitationChart.data.datasets[0].data = precipitation;
            this.precipitationChart.update('none'); // Atualização sem animação
        }
    }

    async updateForecast() {
        if (!this.currentWeather?.forecast) return;

        const forecasts = this.currentWeather.forecast;
        const groupedForecasts = this.groupForecastsByDay(forecasts);

        this.elements.forecastContainer.innerHTML = Object.entries(groupedForecasts).map(([date, dayForecasts]) => {
            const avgTemp = dayForecasts.reduce((sum, f) => sum + f.temp, 0) / dayForecasts.length;
            const mostFrequentWeather = this.getMostFrequent(dayForecasts.map(f => f.weather[0]?.main));
            const iconClass = this.getWeatherIconClass(mostFrequentWeather);

            return `
                <div class="forecast-card">
                    <div class="forecast-date">${this.formatDate(date)}</div>
                    <div class="forecast-icon">
                        <i class="fas ${iconClass}"></i>
                    </div>
                    <div class="forecast-temp">${Math.round(avgTemp)}${this.getTemperatureUnit()}</div>
                    <div class="forecast-desc">${this.translateWeather(mostFrequentWeather)}</div>
                </div>
            `;
        }).join('');
    }

    updateForecastFast() {
        // Atualização rápida da previsão com dados simulados
        if (!this.elements.forecastContainer) return;
        
        const forecastDays = ['Hoje', 'Amanhã', 'Qua', 'Qui', 'Sex'];
        const forecastHTML = forecastDays.map((day, index) => {
            const temp = 20 + Math.random() * 10;
            const weather = ['Clear', 'Clouds', 'Rain'][Math.floor(Math.random() * 3)];
            const iconClass = this.getWeatherIconClass(weather);
            
            return `
                <div class="forecast-card">
                    <div class="forecast-date">${day}</div>
                    <div class="forecast-icon">
                        <i class="fas ${iconClass}"></i>
                    </div>
                    <div class="forecast-temp">${Math.round(temp)}°C</div>
                    <div class="forecast-desc">${this.translateWeather(weather)}</div>
                </div>
            `;
        }).join('');
        
        this.elements.forecastContainer.innerHTML = forecastHTML;
    }

    updateMap() {
        if (!this.map || !this.currentLocation) return;

        const lat = this.currentLocation.lat;
        const lon = this.currentLocation.lon;

        // Atualizar posição do mapa
        this.map.setView([lat, lon], 10);
        
        // Atualizar marcador
        this.mapMarker.setLatLng([lat, lon]);
        
        // Atualizar coordenadas
        this.elements.mapCoordinates.textContent = `${lat.toFixed(4)}, ${lon.toFixed(4)}`;
    }

    async reverseGeocode(lat, lon) {
        try {
            const response = await fetch(`/api/reverse-geocode?lat=${lat}&lon=${lon}`);
            const data = await response.json();
            
            if (data.result) {
                this.currentLocation = { lat, lon };
                this.updateMap();
                await this.fetchWeatherData();
                await this.fetchAlerts();
                await this.fetchRiskAssessment();
            }
        } catch (error) {
            console.error('Erro no reverse geocoding:', error);
        }
    }

    toggleUnits(unit) {
        if (unit === this.currentUnits) return;

        this.currentUnits = unit;
        
        // Atualizar botões ativos
        this.elements.unitBtns.forEach(btn => {
            btn.classList.toggle('active', btn.dataset.unit === unit);
        });

        // Recarregar dados com novas unidades
        this.fetchWeatherData();
    }

    changeChartPeriod(period) {
        // Atualizar botões ativos
        this.elements.chartPeriods.forEach(btn => {
            btn.classList.toggle('active', btn.dataset.period === period);
        });

        // Aqui você pode implementar a lógica para carregar dados de diferentes períodos
        console.log(`Mudando período do gráfico para: ${period}`);
    }

    changeMapType(type) {
        // Remover todas as camadas
        Object.values(this.mapLayers).forEach(layer => {
            this.map.removeLayer(layer);
        });

        // Adicionar nova camada
        this.mapLayers[type.replace('Map', '')].addTo(this.map);

        // Atualizar botões ativos
        this.elements.mapBtns.forEach(btn => {
            btn.classList.toggle('active', btn.id === type);
        });
    }

    updateLocationInfo(city) {
        const locationInfo = document.getElementById('locationInfo');
        if (locationInfo) {
            locationInfo.innerHTML = `
                <i class="fas fa-map-marker-alt"></i>
                <span>${city.display_name}</span>
            `;
        }
    }

    updateStatusBar() {
        if (this.lastUpdate) {
            this.elements.lastUpdate.textContent = `Última atualização: ${this.lastUpdate.toLocaleTimeString('pt-BR')}`;
        }
        
        this.elements.connectionStatus.textContent = 'Conectado';
        this.elements.connectionStatus.style.color = '#10b981';
    }

    async refreshData() {
        if (!this.currentLocation) return;
        
        this.showLoading();
        try {
            await Promise.all([
                this.fetchWeatherData(),
                this.fetchAlerts(),
                this.fetchRiskAssessment()
            ]);
        } catch (error) {
            console.error('Erro ao atualizar dados:', error);
            this.showError('Erro ao atualizar dados');
        } finally {
            this.hideLoading();
        }
    }

    async exportPDF() {
        if (!this.currentWeather) {
            this.showError('Nenhum dado disponível para exportar');
            return;
        }

        try {
            this.showLoading();
            const response = await fetch('/api/report', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    location: this.currentLocation,
                    weather_data: this.currentWeather,
                    timestamp: new Date().toISOString()
                })
            });

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `climateguardian-report-${new Date().toISOString().split('T')[0]}.pdf`;
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                window.URL.revokeObjectURL(url);
            } else {
                throw new Error('Erro ao gerar PDF');
            }
        } catch (error) {
            console.error('Erro ao exportar PDF:', error);
            this.showError('Erro ao exportar PDF');
        } finally {
            this.hideLoading();
        }
    }

    startAutoRefresh() {
        this.autoRefreshInterval = setInterval(() => {
            if (!document.hidden) {
                this.refreshData();
            }
        }, 5 * 60 * 1000); // 5 minutos
    }

    pauseAutoRefresh() {
        if (this.autoRefreshInterval) {
            clearInterval(this.autoRefreshInterval);
        }
    }

    resumeAutoRefresh() {
        this.startAutoRefresh();
    }

    // Métodos utilitários
    getTemperatureUnit() {
        return this.currentUnits === 'imperial' ? '°F' : '°C';
    }

    getWindUnit() {
        return this.currentUnits === 'imperial' ? 'mph' : 'km/h';
    }

    getWeatherIconClass(weatherMain) {
        const iconMap = {
            'Clear': 'fa-sun',
            'Clouds': 'fa-cloud',
            'Rain': 'fa-cloud-rain',
            'Snow': 'fa-snowflake',
            'Thunderstorm': 'fa-bolt',
            'Drizzle': 'fa-cloud-drizzle',
            'Mist': 'fa-smog',
            'Smoke': 'fa-smog',
            'Haze': 'fa-smog',
            'Dust': 'fa-smog',
            'Fog': 'fa-smog',
            'Sand': 'fa-smog',
            'Ash': 'fa-smog',
            'Squall': 'fa-wind',
            'Tornado': 'fa-wind'
        };
        return iconMap[weatherMain] || 'fa-sun';
    }

    translateWeather(weatherMain) {
        const translations = {
            'Clear': 'Limpo',
            'Clouds': 'Nublado',
            'Rain': 'Chuva',
            'Snow': 'Neve',
            'Thunderstorm': 'Tempestade',
            'Drizzle': 'Chuvisco',
            'Mist': 'Névoa',
            'Smoke': 'Fumaça',
            'Haze': 'Neblina',
            'Dust': 'Poeira',
            'Fog': 'Neblina',
            'Sand': 'Areia',
            'Ash': 'Cinzas',
            'Squall': 'Rajada',
            'Tornado': 'Tornado'
        };
        return translations[weatherMain] || weatherMain;
    }

    groupForecastsByDay(forecasts) {
        const grouped = {};
        forecasts.forEach(forecast => {
            const date = new Date(forecast.dt * 1000).toDateString();
            if (!grouped[date]) {
                grouped[date] = [];
            }
            grouped[date].push(forecast);
        });
        return grouped;
    }

    getMostFrequent(array) {
        const counts = {};
        array.forEach(item => {
            counts[item] = (counts[item] || 0) + 1;
        });
        return Object.keys(counts).reduce((a, b) => counts[a] > counts[b] ? a : b);
    }

    formatDate(dateString) {
        const date = new Date(dateString);
        return date.toLocaleDateString('pt-BR', {
            weekday: 'short',
            month: 'short',
            day: 'numeric'
        });
    }

    // Métodos de UI
    showLoading() {
        this.elements.loadingOverlay.style.display = 'flex';
    }

    hideLoading() {
        this.elements.loadingOverlay.style.display = 'none';
    }

    showError(message) {
        this.elements.errorMessage.textContent = message;
        this.elements.errorModal.style.display = 'flex';
    }

    hideError() {
        this.elements.errorModal.style.display = 'none';
    }

    retryOperation() {
        this.hideError();
        this.refreshData();
    }

    // Métodos de Cache (implementação básica)
    getFromCache(key) {
        const cachedData = localStorage.getItem(key);
        if (cachedData) {
            return JSON.parse(cachedData);
        }
        return null;
    }

    saveToCache(key, data) {
        localStorage.setItem(key, JSON.stringify(data));
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', () => {
    window.climateGuardian = new ClimateGuardian();
});

// Adicionar estilos para os novos elementos
const additionalStyles = `
    .alert-item {
        background: rgba(212, 175, 55, 0.1);
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1rem;
        border-left: 4px solid #d4af37;
    }

    .alert-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.5rem;
    }

    .alert-severity {
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }

    .alert-severity.baixo { background: #10b981; color: white; }
    .alert-severity.moderado { background: #f59e0b; color: white; }
    .alert-severity.alto { background: #ef4444; color: white; }
    .alert-severity.crítico { background: #7c2d12; color: white; }

    .alert-time {
        font-size: 0.8rem;
        color: #64748b;
    }

    .alert-message {
        font-weight: 500;
        margin-bottom: 0.5rem;
        color: #0a1428;
        color: #0a1428;
    }

    .alert-recommendation {
        font-size: 0.9rem;
        color: #64748b;
        font-style: italic;
    }

    .forecast-card {
        background: rgba(212, 175, 55, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid rgba(212, 175, 55, 0.2);
        transition: all 0.3s ease;
    }

    .forecast-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(212, 175, 55, 0.2);
    }

    .forecast-date {
        font-weight: 600;
        color: #0a1428;
        margin-bottom: 1rem;
        font-size: 0.9rem;
    }

    .forecast-icon {
        font-size: 2rem;
        color: #d4af37;
        margin-bottom: 1rem;
    }

    .forecast-temp {
        font-size: 1.5rem;
        font-weight: 700;
        color: #0a1428;
        margin-bottom: 0.5rem;
    }

    .forecast-desc {
        font-size: 0.9rem;
        color: #64748b;
    }

    .info-message {
        position: fixed;
        top: 20px;
        right: 20px;
        background: #3b82f6;
        color: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        z-index: 1000;
        max-width: 400px;
        animation: slideIn 0.3s ease;
    }

    .info-content {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .info-close {
        background: none;
        border: none;
        color: white;
        font-size: 1.2rem;
        cursor: pointer;
        margin-left: auto;
        padding: 0;
        width: 20px;
        height: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .info-close:hover {
        opacity: 0.8;
    }

    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
`;

// Adicionar estilos ao documento
const styleSheet = document.createElement('style');
styleSheet.textContent = additionalStyles;
document.head.appendChild(styleSheet);
