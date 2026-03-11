from supabase import create_client, Client
import os

class SupabaseHandler:
    def __init__(self, url: str, key: str):
        self.supabase: Client = create_client(url, key)

    def get_tasks_with_supabase_urls(self):
        """
        Busca tarefas que ainda têm URLs do Supabase Bucket.
        """
        # Filtro simplificado, refinamos no código se necessário
        response = self.supabase.table("tasks") \
            .select("id, title, file_url") \
            .not_.is_("file_url", "null") \
            .execute()
        
        # Filtra localmente os que contêm padrão de bucket do supabase
        tasks = []
        for task in response.data:
            url = task.get("file_url", "")
            if "supabase.co/storage/v1/object/public/" in url:
                tasks.append(task)
        
        return tasks

    def update_task_url(self, task_id: str, new_url: str):
        """
        Atualiza o link de uma tarefa específica.
        """
        return self.supabase.table("tasks") \
            .update({"file_url": new_url}) \
            .eq("id", task_id) \
            .execute()
