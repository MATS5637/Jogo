## Visual settings for the phone interface and scene backgrounds.
define PHONE_VISUAL = {
    "screen_rect": (0.382177, 0.110521, 0.238038, 0.8640),
    "frame": "images/phone/phone_scene_front.png",
    "background": "images/phone/phone_scene_back.png",
    "wallpaper": "images/phone/phone_wallpaper.png",
    "colors": {
        "ink": "#101321",
        "text": "#f8f1ff",
        "accent": "#d9a8f4",
    },
    "texts": {
        "phone_name": "ENTRE LINHAS",
        "decorative_notice": "N\u00e3o preciso disso agora",
        "game_name": "COUNT",
    },
    "dock": (
        ("Mensagens", "icon_messages.png", "MSG"),
        ("M\u00fasica", "icon_music.png", "M\u00fasicas"),
        ("Galeria", "icon_gallery.png", "Galeria"),
        ("Count", "icon_count.png", "Jogo"),
    ),
    "decorative_apps": (
        ("Rel\u00f3gio", "icon_deco_01.png"),
        ("Calend\u00e1rio", "icon_deco_02.png"),
        ("Clima", "icon_deco_03.png"),
        ("Notas", "icon_deco_04.png"),
        ("Calculadora", "icon_deco_05.png"),
        ("C\u00e2mera", "icon_deco_06.png"),
        ("Mapas", "icon_deco_07.png"),
        ("Arquivos", "icon_deco_08.png"),
        ("Configura\u00e7\u00f5es", "icon_deco_09.png"),
        ("Compras", "icon_deco_10.png"),
        ("V\u00eddeos", "icon_deco_11.png"),
        ("Sa\u00fade", "icon_deco_12.png"),
    ),
}

define PHONE_SCENE_BACKGROUNDS = {
    "hallway": "images/backgrounds/corridor_sunset.png",
    "bedroom": "images/backgrounds/bedroom_night.png",
}
