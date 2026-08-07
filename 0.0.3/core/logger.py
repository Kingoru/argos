import logging
from rich.logging import RichHandler

from core.config import config


class Logger:

    @staticmethod
    def get():

        logging.basicConfig(
            level=config.LOG_LEVEL,
            format="%(message)s",
            handlers=[
                RichHandler(rich_tracebacks=True)
            ]
        )

        return logging.getLogger("ARGOS")


logger = Logger.get()