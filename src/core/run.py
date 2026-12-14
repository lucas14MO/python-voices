import pyttsx3
from pyttsx3 import Engine

import cmds.speech as speech
import cmds.configure
import cmds.reading
import cmds.help

from cmds.common import say_
from cmds.common import update_config    

from core.register import registered_commands as cmds
from core.io_file import check_and_create

from storage.saving import get_voice_config, VOICE_CONF

def setup_data():
    data_files = {
        VOICE_CONF: "roa/es\nf\n4\n115",
        "database.db": ""
    }

    check_and_create(data_files)

def start_engine() -> Engine|None:
    engine = pyttsx3.init()
    
    if not isinstance(engine, Engine):
        print("No se pudo iniciar el modulo de voz del sistema")
        return None
    
    update_config(engine, conf=get_voice_config())
    
    return engine

def run_engine(args: list[str]) -> int:
    setup_data()
    
    engine = start_engine()
    
    if not engine:
        return 1

    fn = cmds.get(args[1])

    r = fn(engine, args[2:]) if fn else speech.say_formated(engine, args[1:])
    
    if r == 1:
        print("revisar 'pyv help', 'pyv -h', o 'pyv --help'")
        say_(engine, "revisar 'pyv help', 'pyv -h', o 'pyv --help'")

    engine.stop()
    
    return r