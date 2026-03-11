# Plano de Automação: Migração de Links (Supabase Storage -> Google Drive)

## 1. Objetivo
Substituir URLs de arquivos PDF hospedados no Supabase Bucket por URLs correspondentes do Google Drive na tabela `tasks`. Isso visa liberar espaço no Supabase Storage sem quebrar o acesso aos documentos.

## 2. Configuração do Ambiente e Dependências

Este projeto utiliza `uv` para gerenciamento de dependências.

### Dependências Necessárias
```bash
uv add supabase gspread oauth2client python-dotenv
```

### Variáveis de Ambiente (.env)
```env
# Supabase
SUPABASE_URL="https://seu-projeto.supabase.co"
SUPABASE_SERVICE_KEY="sua-service-role-key"

# Google Drive / Sheets
GOOGLE_APPLICATION_CREDENTIALS="credentials.json"
GOOGLE_SHEET_ID="18sbYMXnc_UGfx9UO_6-z8e3OBJHeDk5ZR-qxfx4i9bM"
GOOGLE_SHEET_TAB="2026"
```

## 3. Fluxo de Execução

### Fase 1: Coleta de Dados da Planilha (Google Sheets)
- Conectar à planilha usando o ID e a aba `2026`.
- Mapear as colunas por índice/nome:
    - `row[0]`: **Nº OFICIO**
    - `row[2]`: **ESCOLA**
    - `row[3]`: **PEDIDO**
    - `row[8]`: **URL** (Nova URL do Google Drive)

### Fase 2: Mapeamento do Supabase
- Consultar a tabela `tasks`.
- Filtrar registros onde `file_url` contenha o padrão do bucket do Supabase (ex: `supabase.co/storage/v1/object/public/`).
- Campos necessários para a query: `id`, `title`, `file_url`.

### Fase 3: Lógica de Comparação (Match)
O cruzamento de dados será feito comparando o campo `title` do Supabase com o template gerado a partir da planilha:
- **Template de Comparação:** `f"[{Nº OFICIO}]{PEDIDO}_{ESCOLA}"`
- **Processo:**
    1. Gerar a string de template para cada linha da planilha.
    2. Comparar com o campo `title` retornado pelo Supabase.
    3. Se houver match exato e a `file_url` for do Supabase, marcar para atualização com a nova `URL` (Drive).

### Fase 4: Execução do Update
- Executar o comando: `supabase.table("tasks").update({"file_url": drive_url}).eq("id", task_id)`.
- Gerar logs detalhados:
    - `[SUCESSO]`: Link atualizado para a tarefa X.
    - `[AVISO]`: Título encontrado, mas a URL já era do Drive.
    - `[ERRO]`: Título da planilha não localizado no Supabase.
- **Dry Run:** Flag para apenas imprimir as mudanças previstas no terminal.

## 4. Estrutura de Dados Sugerida (Python)
- `GoogleSheetHandler`: Extrai dados e monta o dicionário de busca `{title_template: drive_url}`.
- `SupabaseHandler`: Gerencia a conexão, busca registros e aplica os patches.
- `MigrationEngine`: Orquestra o loop de comparação.

## 5. Próximos Passos
- [x] Definir o nome da tabela (`tasks`) e coluna (`file_url`).
- [x] Definir a regra de match via campo `title`.
- [ ] Validar o formato das URLs do Drive (garantir que sejam links públicos/acessíveis).
