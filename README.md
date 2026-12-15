# Qualificador de Leads com IA

Aplicação web para empresas que recebem leads e precisam decidir, com rapidez e critério, quem deve ser atendido primeiro.

O sistema recebe e organiza leads, estima a probabilidade de conversão com machine learning, apresenta métricas e insights em dashboard e permite registrar o resultado comercial para melhorar as próximas previsões.

## O que o projeto faz

- Cadastro e organização de clientes e leads
- Previsão de conversão e priorização de atendimento
- Dashboard com métricas, funis, insights e “ação do dia”
- Registro de venda confirmada ou negada para retroalimentar o modelo
- Exportação de leads em CSV com proteções para planilhas
- Autenticação, planos e billing
- Modo demo para apresentação do produto
- Landing page, páginas de planos/preços, login e onboarding

## Stack

- **Backend:** Python, Flask, Flask-Login, Flask-CORS e Flask-Limiter
- **Dados e ML:** PostgreSQL, pandas, NumPy e scikit-learn
- **Infraestrutura:** Redis, Gunicorn, Alembic, Sentry e deploy no Render
- **Frontend:** HTML, CSS e JavaScript
- **Qualidade:** testes com pytest e smoke tests

## Arquitetura

```text
blueprints/   Rotas de autenticação, administração, billing, leads e ML
services/     Regras de negócio, ML, cache, validação e integrações
models/       Modelos de dados
migrations/   Migrações do banco com Alembic
static_site/  Landing page, dashboard, demo, login e onboarding
tests/        Testes automatizados
docs/         Operação e deploy
```

## Segurança e operação

- Variáveis sensíveis fora do código, com arquivos de exemplo de ambiente
- Headers de segurança e CORS com allowlist explícita
- Rate limiting e suporte a anti-spam com Turnstile
- Logs estruturados, request ID e observabilidade com Sentry
- Guia operacional em `docs/OPERATIONS_RENDER.md`

## Como rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Configure as variáveis obrigatórias no `.env` antes de iniciar. Para produção, siga o checklist em `docs/OPERATIONS_RENDER.md`.

## Status

Projeto em evolução, construído como produto SaaS para qualificação e priorização comercial de leads.
