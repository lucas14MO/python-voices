import pyttsx3
from pyttsx3 import Engine
from pyttsx3.voice import Voice

from core.register import register_cmd, Args

@register_cmd("--help")
@register_cmd("-h")
def help_cmd(e: Engine, args: Args):

    print(
        """
Uso: pyv [--opciones] [args...] [--params=...]
Interfaz simple para reproducir texto a voz con pyttsx3. 

    pyv [texto...] [--conf=...]        Invocacion directa. Reproduce a voz todos los textos ingresados a excepcion de los parametros.
        --voice=                       - Configura la voz(locale), revisar los instalados en el SO; por defecto usa 'roa/es'
        --gender=                      - Modifica el genero entre m o f (masculino/femenino).
        --pitch=                       - Cambia el tono de la voz, entre 1, 2, 3 y 4. Donde, 1 es agudo y 4 grave.
        --rate=                        - Velocidad de la reproduccion; por defecto 110.
        Nota:                          Si no se ingresa algun parametro opcional, se usa la configuracion en disco para ese/esos parametro/s.
    
    --say [texto...]                     Reproduce en voz los textos ingresados, usa la configuracion en disco.
    --sayf [texto...] [--conf=...]       Identico a invocacion directa, pero mas verboso.
        
    --conf                               Devuelve la configuracion guardada en disco.
    --conf [--conf=...]                  - Similar a sayf, pero para guardar una nueva configuracion en disco.
    --conf --def                         - Restaura la configuracion en disco por la de defecto("roa/es", "f", 2, 110).

    --read <nombre> [--conf=]            Busca en la db local una entrada con el nombre ingraso y reproduce a voz el texto guadado. Acepta configuracion como sayf.
    --write <nombre> <mensaje>           Crea una entrada de mensaje por el nombre, si no existe, en la db local.
    
Status Exit:
    0: Ok
    1: No Ok
"""
    )

    return 0