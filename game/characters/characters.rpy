## Todos os nomes podem ser trocados aqui sem alterar as cenas.
default protagonist_name = "Protagonista"
define blonde_name = "Nanami"
define popular_name = "Akari"
define gothic_name = "Rei"
define coordinator_name = "Responsável pelo projeto"

define p = Character("[protagonist_name]", color="#c8f1eb")
define l = Character("[blonde_name]", color="#d8efaa")
define v = Character("[popular_name]", color="#ffb3c0")
define g = Character("[gothic_name]", color="#c9b8ff")
define c = Character("[coordinator_name]", color="#f0d6a5")

image nanami = "images/characters/nanami.png"
image akari = "images/characters/akari.png"
image rei = "images/characters/rei.png"
define CAST = {
    "blonde": {"name": blonde_name, "color": "#d5ad68", "accent": "#c3dda0", "tag": "CADERNO DE DESENHO"},
    "popular": {"name": popular_name, "color": "#713c52", "accent": "#f0a6b5", "tag": "REGISTRO DO DIA"},
    "gothic": {"name": gothic_name, "color": "#332d47", "accent": "#b9a0eb", "tag": "FONES · MODO AMBIENTE"},
}

