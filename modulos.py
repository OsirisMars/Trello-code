import requests
from tokens import *

def listar_boards():
    """Lista todos os boards do usuário."""
    url = "https://api.trello.com/1/members/me/boards"
    params = {"key": API_KEY, "token": TOKEN} # type: ignore
    try:
        resp = requests.get(url, params=params)
        resp.raise_for_status()  # Lança um erro para códigos de status HTTP ruins
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao listar boards: {e}")
        return None

def listar_listas(board_id):
    """Lista as listas de um board específico."""
    url = f"https://api.trello.com/1/boards/{board_id}/lists"
    params = {"key": API_KEY, "token": TOKEN}
    try:
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao listar listas: {e}")
        return None

def criar_card(id_lista, nome, descricao):
    """Cria um novo card em uma lista específica."""
    url = "https://api.trello.com/1/cards"
    params = {
        "key": API_KEY,
        "token": TOKEN,
        "idList": id_lista,
        "name": nome,
        "desc": descricao
    }
    try:
        response = requests.post(url, params=params)
        response.raise_for_status()
        print("✅ Card criado com sucesso!")
        print(response.json())
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao criar card: {e}")
        print(f"Código de status: {response.status_code}")
        print(f"Resposta do servidor: {response.text}")

def atualizar_card(card_id, novo_nome=None, nova_desc=None):
    """Atualiza o nome e/ou a descrição de um card."""
    url = f"https://api.trello.com/1/cards/{card_id}"
    params = {"key": API_KEY, "token": TOKEN}
    if novo_nome:
        params['name'] = novo_nome
    if nova_desc:
        params['desc'] = nova_desc

    try:
        resp = requests.put(url, params=params)
        resp.raise_for_status()
        print("✅ Card atualizado com sucesso!")
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao atualizar o card: {e}")
        return None
    
def adicionar_comentario(card_id, comentario):
    """Adiciona um comentário a um card."""
    url = f"https://api.trello.com/1/cards/{card_id}/actions/comments"
    params = {
        "key": API_KEY,
        "token": TOKEN,
        "text": comentario
    }
    try:
        resp = requests.post(url, params=params)
        resp.raise_for_status()
        print("💬 Comentário adicionado com sucesso!")
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao adicionar comentário: {e}")
        return None

def encontrar_card_por_nome(lista_id, nome_card):
    """Encontra um card por seu nome em uma lista específica."""
    url = f"https://api.trello.com/1/lists/{lista_id}/cards"
    params = {"key": API_KEY, "token": TOKEN}
    try:
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        cards = resp.json()
        for card in cards:
            if card['name'].strip().lower() == nome_card.strip().lower():
                return card
        return None
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar card: {e}")
        return None
