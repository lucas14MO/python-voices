from core.io_file import read_data, write_data

VOICE_CONF = "voice.conf"
SAVED_MSGS = "msgs.txt"

class ConfData:
    def __init__(self, data: list[str]) -> None:
        self.voice = data[0].strip()
        self.gender = data[1].strip()
        self.pitch = data[2].strip()
        self.rate = data[3].strip()

    def __str__(self) -> str:
        return f"Conf(\n voice: {self.voice},\ngender: {self.gender},\npitch: {self.pitch},\nrate: {self.rate}\n)"

def get_voice_config() -> ConfData:
    return ConfData(
        read_data(VOICE_CONF)
    )

def save_config(config: ConfData):
    write_data(
        VOICE_CONF,
        f"{config.voice}\n{config.gender}\n{config.pitch}\n{config.rate}\n"
    )

def default_conf() -> ConfData:
    return ConfData(["roa/es", "f", "2", "120"])