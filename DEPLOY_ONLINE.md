# 🚀 Deploy do ClimateGuardian no Render.com

Este guia irá te ajudar a fazer o deploy do ClimateGuardian no Render.com de forma simples e gratuita.

## 📋 Pré-requisitos

- Conta no [GitHub](https://github.com) com o projeto ClimateGuardian
- Conta no [Render.com](https://render.com) (gratuita)
- Chaves de API para NASA e OpenWeatherMap

## 🔑 Obtenção de Chaves de API

### 1. NASA API Key
1. Acesse [api.nasa.gov](https://api.nasa.gov/)
2. Clique em "Get Started"
3. Preencha o formulário com suas informações
4. Copie a chave de API gerada

### 2. OpenWeatherMap API Key
1. Acesse [openweathermap.org](https://openweathermap.org/)
2. Clique em "Sign Up" e crie uma conta gratuita
3. Faça login e acesse "My API Keys"
4. Copie sua chave de API

## 🌐 Deploy no Render.com

### Passo 1: Acessar o Render
1. Acesse [render.com](https://render.com)
2. Faça login ou crie uma conta gratuita
3. Clique em "New +" no dashboard

### Passo 2: Conectar Repositório
1. Selecione "Web Service"
2. Clique em "Connect" ao lado do GitHub
3. Autorize o Render a acessar seus repositórios
4. Selecione o repositório `nasa-space-apps-challenge`

### Passo 3: Configurar o Serviço
Preencha os campos com as seguintes informações:

- **Name**: `climateguardian` (ou o nome que preferir)
- **Environment**: `Python 3`
- **Region**: Escolha a região mais próxima (ex: Oregon para Brasil)
- **Branch**: `main` (ou sua branch principal)
- **Root Directory**: Deixe em branco (padrão)

### Passo 4: Configurar Build e Start
Configure os comandos de build e start:

**Build Command:**
```bash
pip install --upgrade pip && pip install -r requirements.txt
```

**Start Command:**
```bash
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

### Passo 5: Configurar Variáveis de Ambiente
Clique em "Advanced" e adicione as seguintes variáveis:

| Key | Value | Description |
|-----|-------|-------------|
| `PYTHON_VERSION` | `3.11.0` | Versão do Python |
| `PORT` | `8000` | Porta do servidor |
| `HOST` | `0.0.0.0` | Host do servidor |
| `DEBUG` | `false` | Modo de produção |
| `NASA_API_KEY` | `sua_chave_nasa` | Chave da API da NASA |
| `OPENWEATHERMAP_API_KEY` | `sua_chave_openweathermap` | Chave da OpenWeatherMap |
| `SECRET_KEY` | `deixar_vazio` | Será gerada automaticamente |

### Passo 6: Deploy
1. Clique em "Create Web Service"
2. Aguarde o build e deploy (pode levar alguns minutos)
3. O Render irá mostrar a URL do seu serviço

## ✅ Verificação do Deploy

### 1. Testar a Aplicação
- Acesse a URL fornecida pelo Render
- Verifique se a página inicial carrega
- Teste o endpoint `/health`
- Acesse `/frontend` para ver a aplicação principal

### 2. Verificar Logs
- No dashboard do Render, clique em "Logs"
- Verifique se não há erros durante o build
- Confirme que o servidor está rodando

### 3. Testar APIs
- Acesse `/docs` para ver a documentação da API
- Teste alguns endpoints básicos
- Verifique se as chaves de API estão funcionando

## 🔧 Solução de Problemas Comuns

### Erro de Build
**Problema**: Falha durante a instalação das dependências
**Solução**: 
- Verifique se o `requirements.txt` está correto
- Confirme se todas as dependências são compatíveis com Python 3.11
- Verifique os logs de build para erros específicos

### Erro de Porta
**Problema**: Aplicação não consegue iniciar
**Solução**:
- Confirme que a variável `PORT` está configurada
- Verifique se o comando start está correto
- Confirme que o host está configurado como `0.0.0.0`

### APIs não Funcionando
**Problema**: Dados não carregam na aplicação
**Solução**:
- Verifique se as chaves de API estão corretas
- Confirme se as APIs estão ativas
- Teste os endpoints individualmente

### Frontend não Carrega
**Problema**: Página em branco ou erro 404
**Solução**:
- Verifique se os arquivos do frontend estão no repositório
- Confirme se o backend está servindo os arquivos estáticos
- Verifique os logs do servidor

## 📱 Configuração de Domínio Personalizado

### 1. Adicionar Domínio
1. No dashboard do Render, vá em "Settings"
2. Clique em "Custom Domains"
3. Adicione seu domínio
4. Configure os registros DNS conforme instruções

### 2. Configurar HTTPS
- O Render fornece HTTPS automático
- Certificados SSL são gerenciados automaticamente
- Não é necessário configuração adicional

## 🔄 Atualizações Automáticas

### 1. Deploy Automático
- O Render faz deploy automático a cada push para a branch principal
- Você pode configurar branches específicas para deploy
- Deploy manual também está disponível

### 2. Rollback
- O Render mantém histórico de deploys
- Você pode fazer rollback para versões anteriores
- Útil em caso de problemas após atualizações

## 📊 Monitoramento

### 1. Métricas Disponíveis
- Tempo de resposta
- Uso de CPU e memória
- Número de requisições
- Status de saúde do serviço

### 2. Logs
- Logs de aplicação em tempo real
- Logs de build e deploy
- Histórico de erros
- Filtros e busca avançada

## 💰 Custos

### Plano Gratuito
- **Builds**: 750 minutos/mês
- **Runtime**: 750 horas/mês
- **Bandwidth**: 100 GB/mês
- **Suspensão**: Após 15 minutos de inatividade

### Planos Pagos
- **Starter**: $7/mês
- **Standard**: $25/mês
- **Pro**: $50/mês

## 🚀 Otimizações

### 1. Performance
- Use cache para dados estáticos
- Implemente compressão gzip
- Otimize imagens e assets
- Use CDN para arquivos estáticos

### 2. Segurança
- Configure CORS adequadamente
- Use variáveis de ambiente para chaves
- Implemente rate limiting
- Monitore logs de segurança

## 📞 Suporte

### Render Support
- [Documentação oficial](https://render.com/docs)
- [Community forum](https://community.render.com/)
- [Status page](https://status.render.com/)

### ClimateGuardian
- Abra uma issue no GitHub
- Consulte o README.md
- Verifique os logs de erro

## 🎉 Próximos Passos

Após o deploy bem-sucedido:

1. **Teste todas as funcionalidades**
2. **Configure monitoramento**
3. **Implemente CI/CD se necessário**
4. **Configure backup e recuperação**
5. **Documente o processo para a equipe**

---

**🎯 Dica**: O Render é uma excelente escolha para projetos como o ClimateGuardian, oferecendo deploy simples, HTTPS automático e boa performance gratuita. Seu projeto estará online em poucos minutos!
