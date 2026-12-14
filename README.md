
<div align="center">
<h1>PYV - Python Voices CLI</h1>  

 <strong>Text to speech python command line interface</strong>   
 
<p aling="center">
    <img src="https://img.shields.io/badge/Linux-x86__64-FCC624?logo=linux&logoColor=black" alt="Linux x86_64">
    <img src="https://img.shields.io/badge/Python-3.14.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.14.10+">
 </p>

</div>

## Is that AI?
- (es): No, solo una robotica, rara y ligera aplicacion de voz. Pero puedes darselo a tu Agente de IA, para siniestros resultados.
- (en): No, just a robotic, weird, light local voice app. But you can give it to your AI agent, for sinister results.

## Use Case 

- (es): CLI ideal para ser consumido por otros scripts(.sh, .bat, etc). Un modulo independiente para conectar a herramientas/proyectos de domotica, asistentes IA o notificaciones personalizados del sistema.

- (en): CLI perfect to be consumed for other scripts(.sh, .bat, etc). Independent module ready to connect home automation tools/projects, AI assistants or custom system notifications.

## Content
- **[Usage](#usage)**
- **[Requirements](#requirements)**
- **[Install](#install-as-an-app)**

#### Pyttsx3 Repository
- **[pyttsx3 module](https://github.com/nateshmbhat/pyttsx3)**

## Usage

### Execute as an user app 

#### Basics

```sh

pyv --help # you should understand spanish for this :)

# Verbose sintax
pyv --say Hola Mundo!

# Simplier
pyv Hola mundo!

# Multiple args vs one text vs multiple text

pyv Hola mundo # slow reading, word by word

pyv "Hola mundo" # faster reading

pyv "Hola mundo!" "Yo soy Lucas!" # fast into text, slow text by text
```

#### Configure

```sh
# configure on demand
pyv "Hello World!" --voice=en --gender=m
pyv "Hola mundo!" --voice=es --pitch=3 --rate=110

# storage your configure
pyv --conf --voice=en --gender=f
pyv --conf # shows your conf
```

#### Allocate messages 

```sh
pyv --write welcome "Hi, welcome to the future!"
pyv --read welcome --voice=en # also acepts conf on demand

```

#### Consumed by other stuff 

```sh
cat ./somewhere/cpu_data.txt | pyv

cat ./notes.txt | grep "tareas: " | pyv --voice=es --pitch=3 --gender=f

```

### Execute by source code

1. Environment

    **Linux**

    ```sh
    python -m venv .venv && \
    source .venv/bin/activate && \
    pip install -r ./requirements.txt
    ```

2. Go to src/

    ```sh
    cd ./src
    ```

3. Run it

    ```sh
    python -m app.main --help # you should understand spanish for this :)
    python -m app.main Hello World --gender=m --voice=en --pitch=3

    # do cool stuff...
    ```

## Requirements

#### Linux

- (es): pyttsx3 puede pedirte `espeak-ng` y/o otras dependencias.

- (en): pyttsx3 might need `espeak-ng` or/and other dependencies. 

**void linux**

```sh
sudo xbps-install -S espeak-ng
```

**some debian based**

```sh
sudo apt update && sudo apt install espeak-ng libespeak1
```

#### Windows

- (es): Por ahora, el guardado y la base de datos local usan la ruta `~/.config/pyv/`. Por otro lado, pyttsx3 es perfectamente funcional en windows nativamente.

- (en): For now, the storage and local database works using the `~/.config/pyv/` path. However, pyttsx3 is totally functional for windows. 

### More pyttsx3 info: **<a href="https://github.com/nateshmbhat/pyttsx3">pyttsx3 repository</a>**

## Install as an App

- (es): Vas a necesitar pipx en tu sistema.

- (en): You will need pipx on your system.

**void linux**
```sh
sudo xbps-install -S pipx # weird, I know.
```

**normal distro**
```sh
python -m pip install pipx ensurepath
```

### From local

```sh
# root project dir, not on src/ - en la carpeta raiz, no en src/
pip install build # global or with .venv
python -m build

# ensure user path - verificar que pipx apunte a tu local bin
pipx ensurepath # expected: /home/your_user/.local/bin

# the .whl file generated into dist/ - el .whl que se genero dentro de dist/
pipx install ./dist/pyv-x.y.z-py3-none-any.whl
```

### From releases

```sh
# ensure user path - verificar que pipx apunte a tu local bin
pipx ensurepath # expected: /home/your_user/.local/bin

# Choose a release vx.y.z
pipx install https://github.com/lucas14MO/pyvoices/releases/download/vx.y.z/mi_herramienta-x.y.z-py3-none-any.whl   `
```