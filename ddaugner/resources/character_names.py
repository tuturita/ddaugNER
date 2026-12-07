import json
import os
import random
from typing import List


script_dir = os.path.dirname(os.path.abspath(__file__))


class CharacterNamesGazetteer:
    def __init__(self, file_name: str) -> None:
        with open(os.path.join(script_dir, file_name), encoding="utf-8") as f:
            self.names: List[str] = json.load(f)
        if not self.names:
            raise ValueError(f"The character gazetteer {file_name} is empty")

    def random_name(self) -> str:
        return random.choice(self.names)
