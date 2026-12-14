from typing import Any, Callable
from functools import wraps

from pyttsx3 import Engine

type Args = list[str]
type CmdFunc = Callable[[Engine, Args], int]

registered_commands: dict[str, CmdFunc] = {}

def register_cmd(cmd: str) -> Callable[[CmdFunc], CmdFunc]:
    def decorator(fn: CmdFunc) -> CmdFunc:
        @wraps(fn)
        def wrapper(engine, args: Args):
            return fn(engine, args)

        registered_commands[cmd] = wrapper
        return wrapper

    return decorator
