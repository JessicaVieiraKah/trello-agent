import asyncio
import os
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agent.agent import create_trello_agent

# Carrega variáveis de ambiente
load_dotenv()

# Define a API KEY
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")


async def main():
    # Cria o agente
    agent = create_trello_agent()

    # Serviços de sessão
    session_svc = InMemorySessionService()

    # Runner
    runner = Runner(
        agent=agent,
        app_name="trello_agent",
        session_service=session_svc
    )

    # Cria sessão
    session = await session_svc.create_session(
        app_name="trello_agent",
        user_id="eu"
    )

    print("Agente Trello pronto. Digite 'sair' para encerrar.")

    while True:
        msg = input("Você: ").strip()

        if msg.lower() in ("sair", "exit", "quit"):
            break

        if not msg:
            continue

        content = types.Content(
            role="user",
            parts=[types.Part(text=msg)]
        )

        async for event in runner.run_async(
            user_id="eu",
            session_id=session.id,
            new_message=content
        ):
            if event.is_final_response():
                print(f"Agente: {event.content.parts[0].text}")


if __name__ == "__main__":
    asyncio.run(main())