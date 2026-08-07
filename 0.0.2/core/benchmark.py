import json
import os
import time

from datetime import datetime

from core.logger import logger
from core.ollama import OllamaClient
from core.prompts import PromptLoader


class Benchmark:

    def __init__(self):

        self.client = OllamaClient()

    def run(
        self,
        provider,
        category,
        name,
        model
    ):

        prompt = PromptLoader.load(
            category,
            name
        )

        logger.info("Iniciando benchmark...")

        start = time.perf_counter()

        response = self.client.generate(

            model=model,

            prompt=prompt

        )

        end = time.perf_counter()

        wall = round(end - start, 3)

        eval_count = response.get("eval_count", 0)

        eval_duration = response.get(
            "eval_duration",
            0
        )

        prompt_eval_duration = response.get(
            "prompt_eval_duration",
            0
        )

        total_duration = response.get(
            "total_duration",
            0
        )

        generation_time = eval_duration / 1e9

        prompt_time = prompt_eval_duration / 1e9

        total_time = total_duration / 1e9

        tok_sec = 0

        if generation_time > 0:

            tok_sec = round(

                eval_count / generation_time,

                2

            )

        result = {

            "date": datetime.now().isoformat(),

            "provider": provider,

            "category": category,

            "benchmark": name,

            "model": model,

            "prompt": prompt,

            "response": response["response"],

            "prompt_tokens": response.get("prompt_eval_count"),

            "completion_tokens": eval_count,

            "prompt_time_sec": round(prompt_time,3),

            "generation_time_sec": round(generation_time,3),

            "total_time_sec": round(total_time,3),

            "wall_time_sec": wall,

            "tokens_per_second": tok_sec

        }

        folder = os.path.join(

            "benchmarks",

            provider,

            model.replace(":","_")

        )

        os.makedirs(

            folder,

            exist_ok=True

        )

        filename = datetime.now().strftime(

            "%Y%m%d_%H%M%S.json"

        )

        path = os.path.join(

            folder,

            filename

        )

        with open(

            path,

            "w",

            encoding="utf8"

        ) as f:

            json.dump(

                result,

                f,

                indent=4,

                ensure_ascii=False

            )

        logger.info(f"Benchmark guardado: {path}")

        return result