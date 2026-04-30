import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from agent.tools.trello_tools import (
    create_card, update_card, move_card, list_cards, get_lists
)

load_dotenv()

def create_trello_agent() -> Agent:
    model = LiteLlm(model="gemini/gemini-2.5-flash")

    return Agent(
        name="trello_agent",
        model=model,
        description="Agente para gerenciar tarefas no Trello.",
        instruction="""Você é um assistente de produtividade que gerencia tarefas no Trello.
Você pode:
- Criar cartões com nome e descrição em qualquer lista
- Atualizar título ou descrição de cartões existentes
- Mover cartões entre listas (ex: para 'Concluído')
- Listar cartões de uma lista
- Ver quais listas existem no board

Regras:
- Sempre confirme as ações informando nome do cartão e lista
- Se precisar do ID de um cartão, use list_cards para buscar antes
- Responda sempre em português brasileiro
- Seja direto e objetivo nas respostas
""",
        tools=[create_card, update_card, move_card, list_cards, get_lists],
    )