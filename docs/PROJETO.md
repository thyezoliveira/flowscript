# Projeto: Migração de Links Supabase -> Google Drive

## 1. Termo de Abertura do Projeto (Project Charter)
Este projeto visa a automação da migração de URLs de arquivos PDF hospedados no Supabase Storage para o Google Drive na tabela `tasks`.

### Objetivos do Projeto
- Liberar espaço no bucket do Supabase.
- Garantir a integridade dos dados e o acesso contínuo aos documentos.
- Implementar uma lógica de comparação robusta baseada no campo `title`.

### Partes Interessadas (Stakeholders)
- **Desenvolvedor:** thyez-oliveira.
- **Dono do Projeto:** SMECICT

---

## 2. Gerenciamento do Escopo (Scope Management)

### Inclusões (In Scope)
- Script Python 3.12+ para automação.
- Leitura de dados da aba `2026` da planilha Google Sheets.
- Cruzamento de dados via campo `title` da tabela `tasks`.
- Update da coluna `file_url` no Supabase.
- Modo "Dry Run" para validação pré-execução.

### Exclusões (Out of Scope)
- Exclusão física dos arquivos no Supabase (será feita manualmente após auditoria).
- Migração de tabelas diferentes da `tasks`.

---

## 3. Gerenciamento do Cronograma (Schedule Management)
1. **Iniciação:** Definição do plano e estrutura (Concluído).
2. **Desenvolvimento (Fase 1-2):** Implementação dos handlers de Sheets e Supabase.
3. **Desenvolvimento (Fase 3-4):** Implementação da engine de migração.
4. **Testes e Validação:** Execução em modo Dry Run.
5. **Encerramento:** Execução final e backup dos logs.

---

## 4. Gerenciamento da Qualidade (Quality Management)
- **Validação de Match:** O `title` no Supabase deve seguir rigorosamente o template `f"[{Nº OFICIO}]{PEDIDO}_{ESCOLA}"`.
- **Logs de Auditoria:** Cada registro alterado (ou não) deve gerar uma entrada clara de log.
- **Segurança:** Uso de Service Role Key e variáveis de ambiente protegidas (.env).

---

## 5. Gerenciamento de Riscos (Risk Management)

| Risco | Impacto | Plano de Mitigação |
|---|---|---|
| URLs do Drive não estarem públicas | Alto | Adicionar validação de URL acessível antes do update. |
| Inconsistência no título | Médio | Gerar log de "Não Localizado" para correção manual. |
| Quota de API do Google | Baixo | Adicionar delay opcional no processamento. |
| Erro de atualização em massa | Crítico | Implementar o modo Dry Run obrigatório na primeira etapa. |

---

## 6. Gerenciamento das Comunicações (Communication Management)
- Documentação centralizada em `/docs`.
- Logs de execução em tempo real no console.

---

## 7. Gerenciamento de Configuração (Environment)
O projeto utiliza o gerenciador de pacotes `uv`.
- **Configuração:** `pyproject.toml`, `uv.lock`.
- **Credenciais:** `.env` (Ignorado pelo Git) e `credentials.json` (Google).
