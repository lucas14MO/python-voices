import pyttsx3
from pyttsx3 import Engine
from pyttsx3.voice import Voice

from core.register import register_cmd, Args
from core.parsing import parse_args

from storage.saving import get_voice_config

from .common import say_, update_config

from database.schemas import Message
from database.db import get_db, Session

@register_cmd("--read")
def read_cmd(engine: Engine, args: Args):

    # parsing
    argsf, parms = parse_args(args)

    if parms != {}:
        conf = get_voice_config()

        conf.voice = parms.get("voice", conf.voice)
        conf.gender = parms.get("gender", conf.gender)
        conf.pitch = parms.get("pitch", conf.pitch)
        conf.rate = parms.get("rate", conf.rate)

        update_config(engine, conf)

    # Leer del archivo
    if len(argsf) == 1:
        db = get_db()
        
        msg = db.query(Message).filter(Message.name==argsf[0]).first()

        if not msg:
            say_(engine, "No se encontro el mensaje")
            db.close()
            return 1

        say_(engine, msg.desc)
        db.close()

        return 0

    say_(engine, f"No se puede interpretar los argumentos de 'read'. Revisar documentacion")
    return 1

@register_cmd("--write")
def write_cmd(engine: Engine, args: Args):
    
    if len(args) == 2:
        db = get_db()
    
        if db.query(Message).filter(Message.name==args[0]).first() is not None:
            db.close()
            say_(engine, f"El mensaje con el nombre '{args[0]}' ya existe")
    
            return 1
    
        msg = Message(name=args[0][:63], desc=args[1][:249])
        db.add(msg)
        db.commit()
        db.close()
    
        say_(engine, f"Mensaje '{args[0][:63]}' se guardo correctamente")
    
        return 0
    
    say_(engine, f"No se puede interpretar los argumentos de 'write'. Revisar documentacion")
    return 1