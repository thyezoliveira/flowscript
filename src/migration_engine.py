class MigrationEngine:
    def __init__(self, google_handler, supabase_handler):
        self.google_handler = google_handler
        self.supabase_handler = supabase_handler

    def run(self, dry_run=True):
        print(f"--- Iniciando migração (MODO DRY RUN: {dry_run}) ---")
        
        # Coleta dados da planilha
        print("[1/3] Coletando dados do Google Sheets...")
        migration_map = self.google_handler.get_migration_data()
        print(f"   - {len(migration_map)} entradas carregadas da planilha.")

        # Coleta tarefas do Supabase
        print("[2/3] Buscando tarefas no Supabase com URLs legadas...")
        tasks = self.supabase_handler.get_tasks_with_supabase_urls()
        print(f"   - {len(tasks)} tarefas encontradas para análise.")

        # Processamento
        print("[3/3] Cruzando dados e realizando updates...")
        updates_count = 0
        matches_found = 0
        
        for task in tasks:
            task_id = task['id']
            task_title = task['title']
            
            # Tenta encontrar o match pelo título
            if task_title in migration_map:
                drive_url = migration_map[task_title]
                matches_found += 1
                
                if dry_run:
                    print(f"[DRY RUN] Atualizaria '{task_title}' (ID: {task_id}) -> {drive_url}")
                else:
                    try:
                        self.supabase_handler.update_task_url(task_id, drive_url)
                        print(f"[SUCESSO] '{task_title}' atualizado!")
                        updates_count += 1
                    except Exception as e:
                        print(f"[ERRO] Falha ao atualizar '{task_title}': {e}")
            else:
                # Opcional: Log de títulos não encontrados para auditoria
                pass

        print(f"\n--- Resumo Final ---")
        print(f"Matches encontrados: {matches_found}")
        print(f"Updates realizados: {updates_count if not dry_run else '[Modo de Teste]'}")
        print(f"-------------------")
