# FlowScript - Migração Supabase para Google Drive

Automação para migração de links de anexos PDF da tabela `tasks` no Supabase Storage para o Google Drive, baseando-se em uma planilha de controle.

## 🚀 Objetivo
Migrar dinamicamente a coluna `file_url` no banco de dados para apontar para o Google Drive, liberando espaço de armazenamento no Supabase Bucket sem perda de dados.

## 🛠️ Tecnologias
- **Linguagem:** Python 3.12+
- **Gerenciador:** [uv](https://github.com/astral-sh/uv)
- **APIs:** Supabase Python SDK, GSpread (Google Sheets API).

## 📂 Estrutura de Documentação
- [Plano de Automação](docs/plano.md): Detalhes técnicos e fluxo de execução.
- [Projeto (PMBOK)](docs/PROJETO.md): Governança, escopo e riscos.

## ⚙️ Instalação
Certifique-se de ter o `uv` instalado.

```bash
# Sincronizar dependências
uv sync
```

## 🔐 Configuração
1. Renomeie o arquivo `.env.example` para `.env` e preencha as chaves:
   - `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`.
   - `GOOGLE_SHEET_ID`, `GOOGLE_SHEET_TAB`.
2. Adicione seu `credentials.json` (Google Cloud Service Account) na raiz.

## 🏃 Execução
Para rodar o script (após implementação):
```bash
python main.py --dry-run
```
Use a flag `--dry-run` para visualizar as alterações sem aplicar no banco de dados.
