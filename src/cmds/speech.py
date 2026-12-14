import pyttsx3
from pyttsx3 import Engine
from pyttsx3.voice import Voice

from core.register import register_cmd, Args
from core.parsing import parse_args

from storage.saving import get_voice_config

from .common import say_, update_config

@register_cmd("--say")
def say_cmd(engine: Engine, args: Args):

    for a in args:
        say_(engine, a)

    return 0

@register_cmd("--sayf")
def say_formated(engine: Engine, args: Args):

    to_say, parms = parse_args(args)

    if parms != {}:
        conf = get_voice_config()
        
        conf.voice = parms.get("voice", conf.voice)
        conf.gender = parms.get("gender", conf.gender)
        conf.pitch = parms.get("pitch", conf.pitch)
        conf.rate = parms.get("rate", conf.rate)
        
        update_config(engine, conf)

    for msg in to_say:
        say_(engine, msg)

    return 0