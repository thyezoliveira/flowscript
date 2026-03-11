import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os

class GoogleSheetHandler:
    def __init__(self, credentials_path, sheet_id, tab_name):
        self.credentials_path = credentials_path
        self.sheet_id = sheet_id
        self.tab_name = tab_name
        self.client = self._authenticate()

    def _authenticate(self):
        # Escopos atualizados e recomendados para Google Sheets + Drive
        scope = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]
        if not self.credentials_path or not os.path.exists(self.credentials_path):
            raise FileNotFoundError(f"Arquivo de credenciais não encontrado: {self.credentials_path}")
            
        creds = ServiceAccountCredentials.from_json_keyfile_name(self.credentials_path, scope)
        return gspread.authorize(creds)

    def get_migration_data(self):
        """
        Retorna um dicionário mapeando o title_template para a URL do Drive.
        Template: f"[{Nº OFICIO}]{PEDIDO}_{ESCOLA}"
        """
        if not self.sheet_id or not self.tab_name:
            raise ValueError("GOOGLE_SHEET_ID ou GOOGLE_SHEET_TAB não definidos no ambiente (.env)")

        try:
            spreadsheet = self.client.open_by_key(self.sheet_id)
            sheet = spreadsheet.worksheet(self.tab_name)
            data = sheet.get_all_values()
        except gspread.exceptions.SpreadsheetNotFound:
            raise Exception(f"Planilha não encontrada. Verifique o ID: {self.sheet_id}")
        except gspread.exceptions.WorksheetNotFound:
            raise Exception(f"Aba '{self.tab_name}' não encontrada na planilha.")
        except gspread.exceptions.APIError as e:
            raise Exception(f"Erro na API do Google: {e}. Verifique se o e-mail da Service Account tem acesso à planilha.")
        except Exception as e:
            raise Exception(f"Falha inesperada ao acessar a planilha: {e}")
        
        # Pula o cabeçalho se houver
        records = {}
        for row in data[1:]:
            try:
                # row[0]: Nº OFICIO, row[2]: ESCOLA, row[3]: PEDIDO, row[8]: URL
                oficio = row[0].strip()
                escola = row[2].strip()
                pedido = row[3].strip()
                drive_url = row[8].strip()

                if oficio and escola and pedido and drive_url:
                    title_template = f"[{oficio}]{pedido}_{escola}"
                    records[title_template] = drive_url
            except IndexError:
                continue
        
        return records
