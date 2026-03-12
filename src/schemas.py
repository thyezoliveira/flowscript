from pydantic import BaseModel
from typing import Dict, List, Optional, Union

# --- PERSONAGENS (Races, Classes, Caminhos) ---
class AtributosIniciais(BaseModel):
    Força: Optional[int] = None
    Agilidade: Optional[int] = None
    Inteligência: Optional[int] = None
    Vontade: Optional[int] = None
    macho: Optional[Dict[str, int]] = None
    fêmea: Optional[Dict[str, int]] = None

class Raca(BaseModel):
    nome: str
    atributos_iniciais: Optional[AtributosIniciais] = None
    habilidade_automatica: Optional[str] = None
    descricao_habilidade: Optional[str] = None
    descricao_fisica: Optional[str] = None
    língua_natal: Optional[str] = None
    nativo_de: Optional[str] = None

class Classe(BaseModel):
    nome: str
    bonus_atributos: Dict[str, int]
    habilidade_automatica: str
    descricao_habilidade: str

class CaminhoAvancado(BaseModel):
    nome: str
    requisitos: str
    habilidade_automatica: str
    descricao_habilidade: str

# --- HABILIDADES ---
class HabilidadeGeral(BaseModel):
    nome: str
    tipo: str
    categoria: str
    requisitos: str
    descricao: str
    mana: Optional[int] = None
    dificuldade: Optional[int] = None

# --- CIDADES ---
class Cidade(BaseModel):
    nome: str
    status: str
    localizacao: str
    populacao: str
    races_predominantes: str
    governante: str
    tipo_de_governo: str
    linguagem: str
    comercio: str
    pontos_de_interesse: str

class Instituicao(BaseModel):
    nome: str
    localizacao: str
    populacao: str
    governo: str
    linguagem: str
    comercio: str
    descricao: str
