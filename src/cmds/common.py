from pyttsx3 import Engine

from storage.saving import ConfData

def say_(engine: Engine, msg: str):
    engine.say(msg)
    engine.runAndWait()

def update_config(engine: Engine, conf: ConfData):
    engine.setProperty("voice", f"{conf.voice}+{conf.gender}{conf.pitch}")
   
    engine.setProperty("rate", conf.rate)