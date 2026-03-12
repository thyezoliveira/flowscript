# Plano de Desenvolvimento: MBgen (Mighty Blade API)

O **MBgen** é uma API desenvolvida em FastAPI projetada para servir dados estruturados do sistema de RPG brasileiro **Mighty Blade**. Esta API servirá como backend para outras ferramentas e aplicações consumirem informações de raças, classes, habilidades e cidades.

## 1. Estrutura do Projeto
- `data/`: Arquivos JSON com a base de dados do sistema.
- `src/`: Código fonte da API FastAPI.
- `docs/`: Documentação da API e planejamento.

## 2. Funcionalidades da API (Endpoints)
- **Raças:** Listagem e detalhes de raças, incluindo atributos e habilidades automáticas.
- **Classes:** Listagem de classes, bônus de atributos e habilidades iniciais.
- **Habilidades:** Consulta de habilidades gerais e avançadas com seus requisitos.
- **Cidades:** Informações detalhadas sobre as metrópoles de Tebryn.

## 3. Tecnologias
- **Linguagem:** Python 3.12+
- **Framework:** FastAPI
- **Servidor:** Granian + Caddy
- **Gerenciamento:** `uv`

## 4. Próximos Passos
1. Adicionar `fastapi` e `granian` ao projeto via `uv`.
2. Criar modelos Pydantic para validação dos dados JSON.
3. Implementar os endpoints básicos de leitura (GET) para os arquivos em `data/`.
