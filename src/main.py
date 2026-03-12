from fastapi import FastAPI, HTTPException, APIRouter
from fastapi.responses import HTMLResponse
from typing import List, Dict
from .database import get_db
from .schemas import Raca, Classe, CaminhoAvancado, HabilidadeGeral, Cidade, Instituicao

app = FastAPI(title="MBgen - Mighty Blade API", version="0.1.0")
api_router = APIRouter(prefix="/api")

db = get_db()

@api_router.get("/")
def read_root():
    return {
        "message": "Seja bem-vindo ao MBgen API - Mighty Blade Data Service",
        "versão": "0.1.0",
        "recursos_disponíveis": {
            "raças": len(db["personagens"].get("races", [])),
            "classes": len(db["personagens"].get("classes", [])),
            "caminhos_avançados": len(db["personagens"].get("caminhos_avancados", [])),
            "habilidades_gerais": len(db["habilidades"].get("habilidades_gerais", [])),
            "cidades_e_metrópoles": len(db["cidades"].get("cidades_e_metropoles", []))
        }
    }

# --- ENDPOINTS RAÇAS ---
@api_router.get("/races", response_model=List[Raca])
def get_races():
    return db["personagens"].get("races", [])

@api_router.get("/races/{nome}", response_model=Raca)
def get_race_by_name(nome: str):
    races = db["personagens"].get("races", [])
    race = next((r for r in races if r["nome"].lower() == nome.lower()), None)
    if not race:
        raise HTTPException(status_code=404, detail="Race not found")
    return race

# --- ENDPOINTS CLASSES ---
@api_router.get("/classes", response_model=List[Classe])
def get_classes():
    return db["personagens"].get("classes", [])

@api_router.get("/classes/{nome}", response_model=Classe)
def get_classe_by_name(nome: str):
    classes = db["personagens"].get("classes", [])
    classe = next((c for c in classes if c["nome"].lower() == nome.lower()), None)
    if not classe:
        raise HTTPException(status_code=404, detail="Class not found")
    return classe

@api_router.get("/caminhos", response_model=List[CaminhoAvancado])
def get_caminhos():
    return db["personagens"].get("caminhos_avancados", [])

# --- ENDPOINTS HABILIDADES ---
@api_router.get("/habilidades", response_model=List[HabilidadeGeral])
def get_habilidades():
    return db["habilidades"].get("habilidades_gerais", [])

@api_router.get("/habilidades/{nome}", response_model=HabilidadeGeral)
def get_habilidade_by_name(nome: str):
    habilidades = db["habilidades"].get("habilidades_gerais", [])
    habilidade = next((h for h in habilidades if h["nome"].lower() == nome.lower()), None)
    if not habilidade:
        raise HTTPException(status_code=404, detail="Ability not found")
    return habilidade

# --- ENDPOINTS CIDADES ---
@api_router.get("/cidades", response_model=List[Cidade])
def get_cidades():
    return db["cidades"].get("cidades_e_metropoles", [])

@api_router.get("/instituicao", response_model=Instituicao)
def get_instituicao():
    return db["cidades"].get("instituicao_independente", {})

# --- ENDPOINT CHARGEN (FICHA INTERATIVA) ---
@api_router.get("/chargen", response_class=HTMLResponse)
def get_chargen_page():
    html_content = """
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>MBgen - Ficha de Personagem Mighty Blade</title>
        <style>
            :root { --primary: #ffcc00; --bg: #121212; --card: #1e1e1e; --text: #e0e0e0; --accent: #333; }
            body { font-family: 'Segoe UI', Tahoma, sans-serif; background-color: var(--bg); color: var(--text); margin: 0; display: flex; height: 100vh; overflow: hidden; }
            
            /* Layout Principal */
            .sheet-container { flex: 1; padding: 2rem; overflow-y: auto; background: radial-gradient(circle at top, #252525, #121212); }
            .sidebar { width: 350px; background-color: var(--card); border-left: 2px solid var(--accent); padding: 1.5rem; overflow-y: auto; box-shadow: -4px 0 15px rgba(0,0,0,0.5); }

            /* Ficha Estilizada */
            .character-sheet { max-width: 800px; margin: 0 auto; background: #fff; color: #000; padding: 2rem; border-radius: 4px; box-shadow: 0 0 20px rgba(0,0,0,0.8); min-height: 1000px; position: relative; }
            .sheet-header { border-bottom: 3px solid #000; margin-bottom: 1rem; padding-bottom: 0.5rem; display: flex; justify-content: space-between; align-items: flex-end; }
            .sheet-header h1 { margin: 0; font-size: 2.5rem; text-transform: uppercase; letter-spacing: 2px; }
            
            .grid-stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-bottom: 2rem; }
            .stat-box { border: 2px solid #000; text-align: center; padding: 0.5rem; border-radius: 8px; }
            .stat-label { font-size: 0.8rem; font-weight: bold; text-transform: uppercase; border-bottom: 1px solid #000; margin-bottom: 4px; }
            .stat-value { font-size: 1.8rem; font-weight: bold; }

            .derived-stats { display: flex; justify-content: space-around; margin-bottom: 2rem; background: #eee; padding: 1rem; border: 1px solid #000; }
            .derived-item { text-align: center; }
            .derived-label { font-size: 0.7rem; font-weight: bold; display: block; }
            .derived-value { font-size: 1.2rem; font-weight: bold; }

            .section-title { background: #000; color: #fff; padding: 4px 10px; font-weight: bold; text-transform: uppercase; margin: 1rem 0; clip-path: polygon(0% 0%, 95% 0%, 100% 50%, 95% 100%, 0% 100%); }
            .ability-item { margin-bottom: 1rem; border-bottom: 1px dotted #ccc; padding-bottom: 0.5rem; }
            .ability-name { font-weight: bold; color: #d32f2f; }

            /* Sidebar Controls */
            h2 { color: var(--primary); border-bottom: 1px solid var(--primary); padding-bottom: 0.5rem; }
            .field { margin-bottom: 1.2rem; }
            label { display: block; margin-bottom: 0.4rem; font-size: 0.9rem; color: #aaa; }
            select, input { width: 100%; padding: 0.6rem; border-radius: 4px; border: 1px solid #444; background: #2a2a2a; color: #fff; }
            .human-bonus { display: none; margin-top: 0.5rem; border: 1px solid var(--primary); padding: 0.5rem; border-radius: 4px; }
        </style>
    </head>
    <body>
        <div class="sheet-container">
            <div class="character-sheet" id="sheet">
                <div class="sheet-header">
                    <h1 id="sheet-name">Herói</h1>
                    <div style="text-align: right">
                        <div id="sheet-race-class">Raça & Classe</div>
                        <div id="sheet-level">Nível 1</div>
                    </div>
                </div>

                <div class="grid-stats">
                    <div class="stat-box"><div class="stat-label">Força</div><div class="stat-value" id="val-for">0</div></div>
                    <div class="stat-box"><div class="stat-label">Agilidade</div><div class="stat-value" id="val-agi">0</div></div>
                    <div class="stat-box"><div class="stat-label">Inteligência</div><div class="stat-value" id="val-int">0</div></div>
                    <div class="stat-box"><div class="stat-label">Vontade</div><div class="stat-value" id="val-von">0</div></div>
                </div>

                <div class="derived-stats">
                    <div class="derived-item"><span class="derived-label">PV (Vida)</span><span class="derived-value" id="val-pv">0</span></div>
                    <div class="derived-item"><span class="derived-label">PM (Mana)</span><span class="derived-value" id="val-pm">0</span></div>
                    <div class="derived-item"><span class="derived-label">Defesa</span><span class="derived-value" id="val-def">0</span></div>
                    <div class="derived-item"><span class="derived-label">Iniciativa</span><span class="derived-value" id="val-ini">0</span></div>
                </div>

                <div class="section-title">Habilidades de Raça</div>
                <div id="list-race-abilities"></div>

                <div class="section-title">Habilidades de Classe</div>
                <div id="list-class-abilities"></div>

                <div class="section-title">Habilidades Gerais</div>
                <div id="list-general-abilities"></div>

                <div class="section-title">Descrição Física</div>
                <p id="sheet-phys" style="font-size: 0.9rem; font-style: italic;"></p>
            </div>
        </div>

        <div class="sidebar">
            <h2>Configurações</h2>
            <div class="field">
                <label>Nome do Personagem:</label>
                <input type="text" id="char-name" placeholder="Ex: Grog, o Forte" oninput="updateSheet()">
            </div>
            
            <div class="field">
                <label>Raça:</label>
                <select id="sel-race" onchange="onRaceChange()"></select>
                <div id="human-bonus-container" class="human-bonus">
                    <label>Bônus Humano (+1):</label>
                    <select id="sel-human-bonus" onchange="updateSheet()">
                        <option value="Força">Força</option>
                        <option value="Agilidade">Agilidade</option>
                        <option value="Inteligência">Inteligência</option>
                        <option value="Vontade">Vontade</option>
                    </select>
                </div>
            </div>

            <div class="field">
                <label>Classe:</label>
                <select id="sel-class" onchange="updateSheet()"></select>
            </div>

            <div class="field">
                <label>Habilidade Geral:</label>
                <select id="sel-ability" onchange="updateSheet()"></select>
            </div>
            
            <p style="font-size: 0.8rem; color: #666; margin-top: 2rem;">
                * Os cálculos de PV e PM baseiam-se na regra: Força x 10 e Vontade x 10.
            </p>
        </div>

        <script>
            let data = { races: [], classes: [], abilities: [] };

            async function init() {
                const [r, c, a] = await Promise.all([
                    fetch('/api/races').then(res => res.json()),
                    fetch('/api/classes').then(res => res.json()),
                    fetch('/api/habilidades').then(res => res.json())
                ]);
                data = { races: r, classes: c, abilities: a };
                
                populate('sel-race', data.races);
                populate('sel-class', data.classes);
                populate('sel-ability', data.abilities);
                updateSheet();
            }

            function populate(id, list) {
                const el = document.getElementById(id);
                el.innerHTML = list.map(i => `<option value="${i.nome}">${i.nome}</option>`).join('');
            }

            function onRaceChange() {
                const race = data.races.find(r => r.nome === document.getElementById('sel-race').value);
                document.getElementById('human-bonus-container').style.display = (race && race.nome === 'Humanos') ? 'block' : 'none';
                updateSheet();
            }

            function updateSheet() {
                const race = data.races.find(r => r.nome === document.getElementById('sel-race').value);
                const clazz = data.classes.find(c => c.nome === document.getElementById('sel-class').value);
                const ability = data.abilities.find(a => a.nome === document.getElementById('sel-ability').value);
                const name = document.getElementById('char-name').value || 'Herói';

                if (!race || !clazz) return;

                // Atributos Base
                let stats = { ...race.atributos_iniciais };
                // Tratar Astérios (Macho/Fêmea - padrão Macho para simplificar aqui)
                if (stats.macho) stats = { ...stats.macho };

                // Bônus de Classe
                for (let s in clazz.bonus_atributos) {
                    stats[s] = (stats[s] || 0) + clazz.bonus_atributos[s];
                }

                // Bônus Humano
                if (race.nome === 'Humanos') {
                    const bonus = document.getElementById('sel-human-bonus').value;
                    stats[bonus]++;
                }

                // Atualizar Ficha
                document.getElementById('sheet-name').textContent = name;
                document.getElementById('sheet-race-class').textContent = `${race.nome} ${clazz.nome}`;
                document.getElementById('val-for').textContent = stats.Força;
                document.getElementById('val-agi').textContent = stats.Agilidade;
                document.getElementById('val-int').textContent = stats.Inteligência;
                document.getElementById('val-von').textContent = stats.Vontade;

                // Derivados
                document.getElementById('val-pv').textContent = stats.Força * 10;
                document.getElementById('val-pm').textContent = stats.Vontade * 10;
                document.getElementById('val-def').textContent = 5 + stats.Agilidade;
                document.getElementById('val-ini').textContent = stats.Agilidade + stats.Inteligência;

                // Descrições
                document.getElementById('sheet-phys').textContent = race.descricao_fisica || "";

                // Listas de Habilidades
                document.getElementById('list-race-abilities').innerHTML = `
                    <div class="ability-item">
                        <span class="ability-name">${race.habilidade_automatica}:</span> ${race.descricao_habilidade}
                    </div>`;
                
                document.getElementById('list-class-abilities').innerHTML = `
                    <div class="ability-item">
                        <span class="ability-name">${clazz.habilidade_automatica}:</span> ${clazz.descricao_habilidade}
                    </div>`;

                document.getElementById('list-general-abilities').innerHTML = ability ? `
                    <div class="ability-item">
                        <span class="ability-name">${ability.nome}:</span> ${ability.descricao}
                        <br><small>Requisitos: ${ability.requisitos}</small>
                    </div>` : "";
            }

            init();
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

app.include_router(api_router)
