import pyttsx3
from pyttsx3 import Engine
from pyttsx3.voice import Voice

from core.register import register_cmd, Args

from storage.saving import get_voice_config, save_config, default_conf, ConfData
from .common import say_, update_config

@register_cmd("--conf")
def configure(engine: Engine, args: Args):

    if len(args) == 0:
        conf = get_voice_config()
        print(
            f"voice: {conf.voice}\ngender: {conf.gender}\npitch: {conf.pitch}\nrate: {conf.rate}\n"
        )

    elif args[0] == "--def":
        save_config(
            default_conf()
        )
        conf = get_voice_config()
        update_config(engine, conf)

        say_(engine, "Configuracion de voz establecida a por defecto")

    else:
        conf = get_voice_config()
        edited = []

        for a in args:
            if a.startswith("--voice="):
                conf.voice = a[8:]
            elif a.startswith("--gender="):
                conf.gender = a[9:]
            elif a.startswith("--pitch="):
                conf.pitch = a[8:]
            elif a.startswith("--rate="):
                conf.rate = a[7:]
            else:
                say_(engine, f"El parametro de configuracion '{a}' es desconocido. No se guardaron cambios")
                return -1

            edited.append(a.split("=")[0][2:])

        save_config(conf)
        update_config(engine, conf)

        say_(engine, f"Nueva configuracion de voz establecida. Se modifico: {', '.join(edited)}")

    return 0