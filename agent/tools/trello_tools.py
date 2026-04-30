import os, requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN   = os.getenv("TRELLO_TOKEN")
BOARD   = os.getenv("TRELLO_BOARD_ID")
BASE    = "https://api.trello.com/1"

def _auth():
    return {"key": API_KEY, "token": TOKEN}

def get_lists() -> dict:
    """Retorna todas as listas do board."""
    r = requests.get(f"{BASE}/boards/{BOARD}/lists", params=_auth())
    r.raise_for_status()
    return {"lists": [{"id": l["id"], "name": l["name"]} for l in r.json()]}

def create_card(name: str, description: str, list_name: str) -> dict:
    """Cria cartão. Args: name=título, description=detalhes, list_name=nome da lista."""
    lists = get_lists()["lists"]
    t = next((l for l in lists if l["name"].lower()==list_name.lower()), None)
    if not t:
        return {"error": f"Lista não encontrada. Disponíveis: {[l['name'] for l in lists]}"}
    r = requests.post(f"{BASE}/cards", params={**_auth(),"name":name,"desc":description,"idList":t["id"]})
    r.raise_for_status()
    c = r.json()
    return {"id": c["id"], "name": c["name"], "url": c["shortUrl"]}

def update_card(card_id: str, name: str = None, description: str = None) -> dict:
    """Atualiza título ou descrição de um cartão existente pelo seu ID."""
    p = {**_auth()}
    if name: p["name"] = name
    if description: p["desc"] = description
    r = requests.put(f"{BASE}/cards/{card_id}", params=p)
    r.raise_for_status()
    c = r.json()
    return {"id": c["id"], "name": c["name"], "updated": True}

def move_card(card_id: str, list_name: str) -> dict:
    """Move cartão para outra lista. Use para marcar como concluído."""
    lists = get_lists()["lists"]
    t = next((l for l in lists if l["name"].lower()==list_name.lower()), None)
    if not t:
        return {"error": f"Lista não encontrada. Disponíveis: {[l['name'] for l in lists]}"}
    r = requests.put(f"{BASE}/cards/{card_id}", params={**_auth(),"idList":t["id"]})
    r.raise_for_status()
    c = r.json()
    return {"id": c["id"], "name": c["name"], "moved_to": list_name}

def list_cards(list_name: str) -> dict:
    """Lista todos os cartões de uma lista específica."""
    lists = get_lists()["lists"]
    t = next((l for l in lists if l["name"].lower()==list_name.lower()), None)
    if not t:
        return {"error": f"Lista não encontrada. Disponíveis: {[l['name'] for l in lists]}"}
    r = requests.get(f"{BASE}/lists/{t['id']}/cards", params=_auth())
    r.raise_for_status()
    return {"list": list_name, "cards": [{"id":c["id"],"name":c["name"],"desc":c["desc"]} for c in r.json()]}