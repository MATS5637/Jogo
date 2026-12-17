## Composições preparadas no editor visual do workspace antes de iniciar o jogo.
init -10 python:
    import json
    import os

    SCENE_LAYOUTS = {}
    try:
        with renpy.file("data/scene_compositions.json") as _layout_file:
            SCENE_LAYOUTS = json.load(_layout_file).get("scenes", {})
    except (IOError, OSError, ValueError, TypeError):
        SCENE_LAYOUTS = {}

    # Migrate older keys that included scenario and caption into roster-only keys.
    # JSON iteration order lets the latest old composition for each roster win.
    for old_key, old_layout in list(SCENE_LAYOUTS.items()):
        if "|" in old_key:
            old_roster = old_key.rsplit("|", 1)[-1]
            SCENE_LAYOUTS[",".join(sorted(old_roster.split(",")))] = old_layout

    SCENE_SPRITES = {"blonde": "nanami", "popular": "akari", "gothic": "rei"}
    SCENE_DEFAULT_X = {"blonde": 0.20, "popular": 0.50, "gothic": 0.80}
    def scene_character_callback(person):
        def callback(event, interact=True, **kwargs):
            if event == "show":
                renpy.store.scene_speaking_person = person
        return callback

    def scene_context(people):
        # Reutiliza o mesmo posicionamento sempre que o elenco for o mesmo,
        # sem depender do cenário, horário ou ordem em que as pessoas entraram.
        return ",".join(sorted(people))

    def scene_layout(people):
        key = scene_context(people)
        saved = SCENE_LAYOUTS.get(key, {})
        if not saved:
            # Compatibilidade com composições antigas, que incluíam cenário
            # e legenda na chave. Entre várias cópias, usa a última salva.
            for old_key, old_layout in SCENE_LAYOUTS.items():
                old_roster = old_key.rsplit("|", 1)[-1]
                if ",".join(sorted(old_roster.split(","))) == key:
                    saved = old_layout
        result = {}
        for index, person in enumerate(people):
            count = len(people)
            if count == 1:
                x = 0.65
            elif count == 2:
                x = 0.35 if index == 0 else 0.65
            else:
                x = SCENE_DEFAULT_X.get(person, (index + 0.5) / count)
            defaults = {"x": x, "y": UI_SPRITE_BOTTOM, "scale": 1.0, "sx": 1.0, "sy": 1.0, "z": 0,
                        "visible": True, "opacity": 1.0, "ground": True, "ratio": True}
            defaults.update(saved.get(person, {}))
            result[person] = defaults
        return result

    def scene_draw_order(people, layout, speaker=None):
        return sorted(people, key=lambda person: (person == speaker, layout[person]["z"]))
