import sys

from rich.console import Console
from rich.table import Table

from core.logger import logger
from core.ollama import OllamaClient
from core.agent_manager import AgentManager
from core.chat import ChatEngine


console = Console()


def chat(agent_name):

    manager = AgentManager()

    agent = manager.get(agent_name)

    if not agent:

        logger.error(
            f"Agente no encontrado: {agent_name}"
        )

        return


    console.rule(
        f"[bold cyan]ARGOS CHAT - {agent.name}[/bold cyan]"
    )


    engine = ChatEngine(agent)


    while True:

        user = input("\nTú > ")


        if user.lower() in [
            "exit",
            "salir",
            "quit"
        ]:

            print("Cerrando Argos...")
            break


        response = engine.send(user)


        console.print(
            f"\n[green]Argos:[/green] {response}"
        )



def main():

    if sys.argv[1] == "analyze":

        from core.memory import MemoryAnalyzer

        analyzer = MemoryAnalyzer()

        while True:

            message = input("\nMensaje > ")

            if message.lower() in [

                "exit",

                "salir",

                "quit"

            ]:

                break

            result = analyzer.analyze(message)

            console.print(result)

        return

    # =========================
    # Modo comandos
    # =========================

    if len(sys.argv) > 1:


        if sys.argv[1] == "chat":

            agent = "conversation"


            if len(sys.argv) > 2:

                agent = sys.argv[2]


            chat(agent)

            return



    # =========================
    # Dashboard Argos
    # =========================


    console.print()


    console.rule(
        "[bold cyan]ARGOS v0.0.3[/bold cyan]"
    )


    client = OllamaClient()


    if not client.health():

        logger.error(
            "No se pudo conectar con Ollama."
        )

        return


    logger.info(
        "Ollama conectado correctamente."
    )


    # =========================
    # Modelos
    # =========================


    models = client.list_models()


    table = Table(
        title="Modelos instalados"
    )


    table.add_column("#")
    table.add_column("Modelo")
    table.add_column("Tamaño")


    for i, model in enumerate(models):

        size = round(
            model["size"] / 1024 / 1024 / 1024,
            2
        )


        table.add_row(

            str(i + 1),

            model["name"],

            f"{size} GB"

        )


    console.print(table)



    # =========================
    # Agentes
    # =========================


    manager = AgentManager()


    agent_table = Table(
        title="Agentes Argos"
    )


    agent_table.add_column("ID")
    agent_table.add_column("Nombre")
    agent_table.add_column("Modelo")


    for key, agent in manager.list().items():


        agent_table.add_row(

            key,

            agent.name,

            agent.model

        )


    console.print(agent_table)



if __name__ == "__main__":

    main()