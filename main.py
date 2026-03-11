import os
import argparse
from dotenv import load_dotenv

from src.google_sheets import GoogleSheetHandler
from src.supabase_handler import SupabaseHandler
from src.migration_engine import MigrationEngine

def main():
    # Carrega variáveis do .env
    load_dotenv()
    
    # Configuração de argumentos CLI
    parser = argparse.ArgumentParser(description="Automação de Migração Supabase -> Drive")
    parser.add_argument("--dry-run", action="store_true", help="Executa apenas a simulação (sem alterar banco)")
    args = parser.parse_args()

    # Inicializa Handlers
    try:
        gh = GoogleSheetHandler(
            credentials_path=os.getenv("GOOGLE_APPLICATION_CREDENTIALS"),
            sheet_id=os.getenv("GOOGLE_SHEET_ID"),
            tab_name=os.getenv("GOOGLE_SHEET_TAB")
        )

        sh = SupabaseHandler(
            url=os.getenv("VITE_SUPABASE_URL"),
            key=os.getenv("VITE_SUPABASE_SERVICE_KEY")
        )

        # Inicializa e roda a engine
        engine = MigrationEngine(gh, sh)
        engine.run(dry_run=args.dry_run)

    except Exception as e:
        print(f"[FALHA CRÍTICA] Erro na execução: {e}")

if __name__ == "__main__":
    main()
