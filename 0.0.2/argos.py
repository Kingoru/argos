from rich.console import Console
from rich.table import Table

from core.logger import logger
from core.ollama import OllamaClient
from core.agent_manager import AgentManager


console = Console()


def main():

    console.print()

    console.rule(
        "[bold cyan]ARGOS v0.0.2[/bold cyan]"
    )


    # =========================
    # Ollama
    # =========================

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
    # Agents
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