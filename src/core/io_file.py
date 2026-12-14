import pathlib
from pathlib import Path
import os

CONFIG_DIR = Path().home() / ".config/py_voices"

def read_data(filename: str) -> list[str]:
    try:
        with open(CONFIG_DIR / filename, "r") as file:
            data = file.readlines()
        
            file.close()

    except OSError as e:
        raise e

    return data

def write_data(filename: str, data: str):
    
    try:
        with open(CONFIG_DIR / filename, "w") as file:
            file.write(data)
            
            file.close()

    except OSError as e:
        raise e

def check_and_create(path_and_content: dict[str, str]):
    "Verifica la existencia de los archivos de guardado y crear versiones por defecto si no existen"

    if not CONFIG_DIR.exists():
        os.makedirs(CONFIG_DIR)

    for pc in path_and_content.items():
        if not (CONFIG_DIR / pc[0]).exists():
            f = open(CONFIG_DIR / pc[0], "w")
            f.write(pc[1])
            f.close()
