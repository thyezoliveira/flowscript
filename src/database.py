import json
from pathlib import Path
from typing import List, Dict, Any

# Caminho para os dados
DATA_DIR = Path(__file__).parent.parent / "data"

def load_json(filename: str) -> Any:
    filepath = DATA_DIR / filename
    if not filepath.exists():
        return {}
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

# Mock da base de dados carregada em memória
def get_db():
    return {
        "personagens": load_json("personagens.json"),
        "habilidades": load_json("habilidades.json"),
        "cidades": load_json("cidades.json")
    }
