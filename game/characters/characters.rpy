## Todos os nomes podem ser trocados aqui sem alterar as cenas.
default protagonist_name = "Protagonista"
define blonde_name = "Nanami"
define popular_name = "Akari"
define gothic_name = "Rei"
define coordinator_name = "Responsável pelo projeto"

define narrator = Character(None, callback=scene_character_callback(None))
define p = Character("[protagonist_name]", color="#c8f1eb", callback=scene_character_callback(None))
define l = Character("[blonde_name]", color="#d8efaa", callback=scene_character_callback("blonde"))
define v = Character("[popular_name]", color="#ffb3c0", callback=scene_character_callback("popular"))
define g = Character("[gothic_name]", color="#c9b8ff", callback=scene_character_callback("gothic"))
define c = Character("[coordinator_name]", color="#f0d6a5", callback=scene_character_callback(None))

image nanami = "images/characters/nanami.png"
image akari = "images/characters/akari.png"
image rei = "images/characters/rei.png"
define CAST = {
    "blonde": {"name": blonde_name, "color": "#d5ad68", "accent": "#c3dda0", "tag": "CADERNO DE DESENHO"},
    "popular": {"name": popular_name, "color": "#713c52", "accent": "#f0a6b5", "tag": "REGISTRO DO DIA"},
    "gothic": {"name": gothic_name, "color": "#332d47", "accent": "#b9a0eb", "tag": "FONES · MODO AMBIENTE"},
}

