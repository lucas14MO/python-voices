

def parse_args(args: list[str]) -> tuple[list[str], dict[str, str]]:
    """
    Recibe una lista de parametros en crudo y devuelve por separado los args y params
    - list[str]: argumentos limpios en orden que aparecieron
    - dict[str, str]: parametro emparejado con su valor, la funcion busca una sintaxis tal que '--key=val' y devuelve {"key": "val"}
    """

    parms = {}
    safe_args = []

    for arg in args:
        if arg.startswith("--"):
            spl = arg.split("=")    # Asume que existe un =
            parms[spl[0][2:]] = spl[1] # ignorar los --    

        else:
            safe_args.append(arg)

    return safe_args, parms