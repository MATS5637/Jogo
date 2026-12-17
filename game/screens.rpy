## Interface própria desenhada com formas Ren'Py. Arte final pode substituir cada placeholder.
default scene_speaking_person = None

transform sprite_fade_in:
    on show:
        alpha (1.0 if persistent.reduce_motion else 0.0)
        linear UI_SPRITE_FADE alpha 1.0

transform next_line_bob:
    yoffset 0
    linear 0.55 yoffset 3
    linear 0.55 yoffset 0
    repeat

transform menu_item_entrance(delay=0.0, duration=0.24):
    on show:
        alpha 0.0
        xoffset -22
        pause delay
        parallel:
            linear duration alpha 1.0
            linear duration xoffset 0

image menu_hydrangea_petals = SnowBlossom("images/ui/hydrangea_petal.png", count=14, xspeed=(-12, 16), yspeed=(18, 34), start=24, fast=True)

screen painted_scene(kind, caption=""):
    zorder 0
    $ place_name = {"classroom":"SALA DE AULA", "classroom_group":"SALA · GRUPO", "hallway":"CORREDOR", "store":"LOJA DE MATERIAIS", "library":"BIBLIOTECA", "shop":"LOJA DE MAQUIAGEM", "game_shop":"LOJA DE VIDEOGAMES", "courtyard":"PÁTIO", "bedroom":"QUARTO"}.get(kind, SCENE_CATALOG.get(kind, {"title":"INSTITUIÇÃO"}).get("title", "INSTITUIÇÃO")).upper()
    $ palette = {
        "classroom": ("#6b8190", "#d5c4a6", "#556d7a"),
        "hallway": ("#657487", "#d5b87e", "#343d50"),
        "store": ("#746b63", "#d7bd88", "#405766"),
        "library": ("#435d5b", "#c8b68c", "#263e44"),
        "shop": ("#604556", "#e1a8a5", "#3b384f"),
        "game_shop": ("#363b59", "#9b8cc4", "#202a42"),
        "courtyard": ("#536f76", "#e4ae83", "#374b56"),
        "bedroom": ("#292d43", "#705d72", "#1b2135"),
    }.get(kind, ("#536575", "#d0b787", "#334452"))
    if kind in ("classroom", "classroom_group"):
        add "images/backgrounds/classroom_rain.png" xysize (config.screen_width, config.screen_height)
    elif kind in PHONE_SCENE_BACKGROUNDS:
        add PHONE_SCENE_BACKGROUNDS[kind] xysize (config.screen_width, config.screen_height)
    else:
        add Solid(palette[0])
        frame:
            xfill True ysize 425 yalign 0.0
            background Solid("#ffffff0b")
        frame:
            xalign 0.5 yalign 0.34
            xsize 720 ysize 255
            background Solid(palette[1] + "55")
            padding (22, 18)
            vbox:
                xalign 0.5 yalign 0.5 spacing 8
                text place_name size 20 color "#ffffffcc" xalign 0.5 bold True
                frame:
                    xsize 630 ysize 123
                    background Solid("#24303a99")
                    text "ENTRE LINHAS" size 18 color "#ffffff99" xalign 0.5 yalign 0.5
        hbox:
            xfill True yalign 0.59
            for i, color in enumerate(("#a2b8ba", "#d8c4a5", "#a3a6bb", "#cbb5a3", "#8e9fa8")):
                null width 0 xfill True
                frame:
                    xsize 120 ysize (110 + (i % 2) * 14)
                    background Solid(color + "bb")
                    yalign 1.0
screen cast_portraits(people=[]):
    zorder 5
    $ speaking_person = scene_speaking_person
    $ scene_layout_data = scene_layout(people)
    $ draw_order = scene_draw_order(people, scene_layout_data, speaking_person)
    for person in draw_order:
        $ data = scene_layout_data[person]
        if data["visible"]:
            $ sprite = SCENE_SPRITES[person]
            $ is_speaking = person == speaking_person
            $ base_height = UI_SINGLE_SPRITE_HEIGHT if len(people) == 1 else UI_GROUP_SPRITE_HEIGHT
            $ display_height = int(config.screen_height * base_height * data["scale"] * (UI_SPEAKER_SCALE if is_speaking else UI_OTHER_SCALE))
            $ sprite_width, sprite_height = renpy.image_size("images/characters/" + sprite + ".png")
            $ display_width = int(display_height * (float(sprite_width) / sprite_height) * data.get("sx", 1.0))
            $ display_height = int(display_height * data.get("sy", 1.0)) if not data["ratio"] else display_height
            $ xpos = int(config.screen_width * data["x"])
            $ ypos = int(config.screen_height * (UI_SPRITE_BOTTOM if data["ground"] else data["y"]))
            if data["ratio"]:
                add Transform(sprite, ysize=display_height, alpha=1.0) xpos xpos xanchor 0.5 ypos ypos yanchor 1.0 at sprite_fade_in
            else:
                add Transform(sprite, xysize=(display_width, display_height), fit="fill", alpha=1.0) xpos xpos xanchor 0.5 ypos ypos yanchor 1.0 at sprite_fade_in

screen say(who, what):
    zorder 10
    style_prefix "say"
    if not main_menu:
        textbutton "•••" action [Function(renpy.force_autosave, True, True), Show("pause_options")] style "options_button":
            xysize (int(config.screen_width * 0.046), int(config.screen_height * 0.08))
            xalign 0.975 yalign 0.075
    $ scene_screen = renpy.get_screen("painted_scene")
    $ scene_caption = scene_screen.scope.get("caption", "") if scene_screen else ""
    if scene_caption:
        frame:
            xmaximum int(config.screen_width * 0.72)
            xminimum int(config.screen_width * 0.14)
            xalign 0.04 yalign 0.055
            background Frame("images/ui/date_label.png", 24, 24)
            padding (int(config.screen_width * 0.014), int(config.screen_height * 0.012))
            text scene_caption size int(config.screen_height * 0.022) color "#eee8f5" bold True
    add "images/ui/bottom_gradient.png" xysize (config.screen_width, int(config.screen_height * 0.39)) xalign 0.5 yalign 1.0
    window:
        id "window"
        xalign 0.5
        yalign UI_DIALOGUE_BOTTOM
        xsize int(config.screen_width * UI_DIALOGUE_WIDTH)
        ysize int(config.screen_height * UI_DIALOGUE_HEIGHT)
        background "images/ui/dialogue_box.png"
        padding (int(config.screen_width * 0.024), int(config.screen_height * 0.035))
        vbox:
            spacing int(config.screen_height * 0.012)
            text what id "what" size int(config.screen_height * 0.034) color UI_TEXT line_spacing int(config.screen_height * 0.006)
            text "▼" size int(config.screen_height * 0.021) color UI_VIOLET_LIGHT xalign 1.0 at next_line_bob
    if who:
        frame:
            xminimum int(config.screen_width * 0.12)
            xmaximum int(config.screen_width * 0.30)
            ysize int(config.screen_height * 0.072)
            xalign 0.075 yalign (UI_DIALOGUE_BOTTOM - UI_DIALOGUE_HEIGHT)
            background Frame("images/ui/name_akari.png" if who == "Akari" else ("images/ui/name_nanami.png" if who == "Nanami" else ("images/ui/name_rei.png" if who == "Rei" else "images/ui/speaker_name.png")), 26, 26)
            padding (int(config.screen_width * 0.018), int(config.screen_height * 0.012))
            text who id "who" size int(config.screen_height * 0.029) color (UI_NAME_COLORS.get(who, UI_TEXT)) xalign 0.5 yalign 0.5
    if not main_menu:
        hbox:
            xalign 0.78 yalign 0.965
            spacing int(config.screen_width * 0.012)
            textbutton "AUTO" action Preference("auto-forward", "toggle") style "dialogue_quick_button"
            textbutton "SKIP" action Skip() style "dialogue_quick_button"
            textbutton "LOG" action ShowMenu("history") style "dialogue_quick_button"

screen choice(items):
    zorder 20
    style_prefix "choice"
    vbox:
        xalign 0.5
        yalign 0.69
        spacing 10
        for i in items:
            textbutton i.caption action i.action xalign 0.5

default _menu_return_to_title = False

screen main_menu():
    tag menu
    default selected_menu = 0
    on "show" action SetScreenVariable("selected_menu", 0)
    key "K_DOWN" action [SetScreenVariable("selected_menu", (selected_menu + 1) % 6), Function(renpy.set_focus, "main_menu", "main_menu_item_%d" % ((selected_menu + 1) % 6))]
    key "s" action [SetScreenVariable("selected_menu", (selected_menu + 1) % 6), Function(renpy.set_focus, "main_menu", "main_menu_item_%d" % ((selected_menu + 1) % 6))]
    key "K_UP" action [SetScreenVariable("selected_menu", (selected_menu - 1) % 6), Function(renpy.set_focus, "main_menu", "main_menu_item_%d" % ((selected_menu - 1) % 6))]
    key "w" action [SetScreenVariable("selected_menu", (selected_menu - 1) % 6), Function(renpy.set_focus, "main_menu", "main_menu_item_%d" % ((selected_menu - 1) % 6))]
    $ sw, sh = config.screen_width, config.screen_height
    $ bg_scale = max(float(sw) / 1680.0, float(sh) / 945.0)
    $ newest_save = latest_menu_save()
    $ footer_version = GAME_MENU["version"]

    add "images/backgrounds/title_menu.png" zoom bg_scale xalign 0.5 yalign 0.5
    if not persistent.reduce_motion:
        add "menu_hydrangea_petals" xysize (sw, sh)
    add "images/ui/title_emerald_gradient.png" zoom bg_scale xalign 0.5 yalign 0.5

    fixed:
        xfill True
        yfill True
        if renpy.loadable("assets/ui/logo.png"):
            add "assets/ui/logo.png":
                xysize (int(sw * 0.32), int(sh * 0.10))
                fit "contain"
                xpos int(sw * 0.055)
                ypos int(sh * 0.135)
        else:
            text GAME_MENU["title"]:
                xpos int(sw * 0.055)
                ypos int(sh * 0.135)
                size int(sh * 0.062)
                color "#e3bf73"
                font "C:/Windows/Fonts/georgia.ttf"
                kerning 2
                outlines [(2, "#1b1208aa", 0, 2)]

        text GAME_MENU["tagline"]:
            xpos int(sw * 0.058)
            ypos int(sh * 0.255)
            size int(sh * 0.024)
            color "#f3ead3"
            italic True
            font "C:/Windows/Fonts/georgia.ttf"
            outlines [(1, "#10120dcc", 0, 1)]

        $ menu_items = [
            ("NOVO JOGO", [Function(menu_confirm_sound), Show("new_game_confirmation")] if newest_save else [Function(menu_confirm_sound), Start()], True),
            ("CONTINUAR", [SetVariable("_menu_return_to_title", False), Function(menu_confirm_sound), FileLoad(newest_save, confirm=False, slot=True)] if newest_save else NullAction(), newest_save is not None),
            ("CARREGAR", [SetVariable("_menu_return_to_title", True), Function(menu_confirm_sound), ShowMenu("load")], True),
            ("CONFIGURA\u00c7\u00d5ES", [SetVariable("_menu_return_to_title", True), Function(menu_confirm_sound), ShowMenu("preferences")], True),
            ("CR\u00c9DITOS", [SetVariable("_menu_return_to_title", True), Function(menu_confirm_sound), ShowMenu("about")], True),
            ("SAIR", [Function(menu_confirm_sound), Quit(confirm=True)], True),
        ]
        vbox:
            xpos int(sw * 0.055)
            ypos int(sh * 0.335)
            spacing int(sh * 0.014)
            for index, (label, item_action, enabled) in enumerate(menu_items):
                button:
                    id ("main_menu_item_%d" % index)
                    xysize (int(sw * 0.39), int(sh * 0.066))
                    background None
                    hover_background None
                    insensitive_background None
                    action item_action
                    sensitive enabled
                    alt label
                    hovered [SetScreenVariable("selected_menu", index), Function(menu_hover_sound)]
                    at menu_item_entrance(0 if persistent.reduce_motion else index * 0.08, 0.001 if persistent.reduce_motion else 0.24)
                    hbox:
                        spacing int(sw * 0.012)
                        yalign 0.5
                        text ("\u25c6  \u2740" if selected_menu == index else ""):
                            xsize int(sw * 0.045)
                            size int(sh * 0.022)
                            color "#d9b45a"
                            yalign 0.5
                        text label:
                            size int(sh * (0.035 if selected_menu == index else 0.031))
                            color ("#fff3d5" if selected_menu == index else ("#8f8979" if not enabled else "#d6ceb9"))
                            kerning 2
                            font "C:/Windows/Fonts/georgia.ttf"
                            outlines ([(2, "#d9b45a88", 0, 0)] if selected_menu == index else [])
                            yalign 0.5

        text "DEMONSTRA\u00c7\u00c3O NARRATIVA \u00b7 v[footer_version]":
            xpos int(sw * 0.058)
            ypos int(sh * 0.91)
            size int(sh * 0.016)
            color "#b79658"
            kerning 1
            font "C:/Windows/Fonts/georgia.ttf"
            outlines [(1, "#11130dcc", 0, 1)]

screen new_game_confirmation():
    key "K_ESCAPE" action Hide("new_game_confirmation")
    modal True
    zorder 400
    add Solid("#080b09cc")
    frame:
        xalign 0.5
        yalign 0.5
        xmaximum int(config.screen_width * 0.48)
        background Frame("images/ui/dialogue_box.png", 26, 26)
        padding (32, 28)
        vbox:
            spacing 18
            text "J\u00e1 existe um jogo salvo. Iniciar um novo jogo?" size 22 color UI_TEXT
            hbox:
                xalign 1.0
                spacing 14
                textbutton "CANCELAR" action Hide("new_game_confirmation") style "menu_back_button"
                textbutton "NOVO JOGO" action [Hide("new_game_confirmation"), Start()] style "menu_back_button"

screen navigation():
    vbox:
        xalign 0.98 yalign 0.05 spacing 7
        textbutton "VOLTAR" action Return() style "small_utility_button"
        textbutton "SALVAR" action ShowMenu("save") style "small_utility_button"
        textbutton "CARREGAR" action ShowMenu("load") style "small_utility_button"
        textbutton "CONFIGURAÇÕES" action ShowMenu("preferences") style "small_utility_button"
        textbutton "MENU PRINCIPAL" action MainMenu() style "small_utility_button"

screen pause_options():
    modal True
    zorder 300
    key "K_ESCAPE" action Hide("pause_options")
    add Solid("#050914cc")
    frame:
        xalign 0.5 yalign 0.5 xsize 500
        background Solid("#192638")
        padding (30, 25)
        vbox:
            xfill True
            spacing 14
            text "PAUSADO" size 30 color "#9fe3dc" bold True xalign 0.5
            textbutton "Voltar ao jogo" action Hide("pause_options") style "menu_button"
            textbutton "Salvar" action [Hide("pause_options"), SetVariable("_menu_return_to_title", False), ShowMenu("save")] style "menu_button"
            textbutton "Carregar jogo" action [Hide("pause_options"), SetVariable("_menu_return_to_title", False), ShowMenu("load")] style "menu_button"
            textbutton "Configurações" action [Hide("pause_options"), ShowMenu("preferences")] style "menu_button"
            textbutton "Histórico" action [Hide("pause_options"), ShowMenu("history")] style "menu_button"
            textbutton "Sair para o menu principal" action [Hide("pause_options"), MainMenu(confirm=True)] style "menu_button"

screen game_menu(title="MENU"):
    tag menu
    modal True
    zorder 1000
    key "K_ESCAPE" action ([SetVariable("_menu_return_to_title", False), Hide("load"), Hide("preferences"), Hide("about"), Hide("history"), Hide("save"), ShowMenu("main_menu")] if _menu_return_to_title else Return())
    add Solid("#080d17f5")
    frame:
        xalign 0.5 yalign 0.5 xsize min(int(config.screen_width * 0.94), 1120) ysize min(int(config.screen_height * 0.94), 690)
        background Solid("#111c2bee")
        padding (38, 28)
        vbox:
            xfill True
            yfill True
            spacing 14
            hbox:
                text title size 34 color "#b5f2e8" bold True
                null width 0 xfill True
                textbutton "VOLTAR  ‹" id "game_menu_back" action ([SetVariable("_menu_return_to_title", False), Hide("load"), Hide("preferences"), Hide("about"), Hide("history"), Hide("save"), ShowMenu("main_menu")] if _menu_return_to_title else Return()) style "menu_back_button"
            frame:
                xfill True
                ysize 2
                background Solid("#6fc8bd")
            viewport:
                id "game_menu_content"
                xfill True
                yfill True
                mousewheel True
                draggable True
                scrollbars "vertical"
                transclude

screen save():
    use game_menu("SALVAR"):
        use file_slots("save")

screen load():
    use game_menu("CARREGAR"):
        use file_slots("load")

screen history():
    use game_menu("HISTÓRICO"):
        viewport:
            xfill True
            yfill True
            scrollbars "vertical"
            mousewheel True
            draggable True
            yinitial 1.0
            vbox:
                xfill True
                spacing 12
                for entry in _history_list:
                    frame:
                        xfill True
                        background Solid("#1b1924")
                        padding (16, 12)
                        vbox:
                            spacing 5
                            if entry.who:
                                text entry.who size 16 color UI_VIOLET_LIGHT bold True
                            text entry.what size 18 color UI_TEXT

screen file_slots(mode):
    vbox:
        spacing 10
        text "O espaço 1 é automático. Os espaços 2 a 6 são saves manuais." size 16 color "#b4c2d3"
        grid 3 2:
            spacing 14
            for display_slot in range(1, 7):
                $ actual_slot = 1 if display_slot == 1 else display_slot - 1
                $ save_page = "auto" if display_slot == 1 else None
                button:
                    xysize (320, 250)
                    padding (12, 10)
                    background Solid("#1b293c")
                    hover_background Solid("#263b52")
                    sensitive mode == "load" or display_slot != 1
                    action ([SetVariable("_menu_return_to_title", False), FileLoad(actual_slot, page=save_page)] if mode == "load" else (NullAction() if display_slot == 1 else FileSave(actual_slot)))
                    vbox:
                        xfill True
                        spacing 7
                        text ("1 · AUTOSAVE" if display_slot == 1 else "[display_slot] · SAVE MANUAL") size 15 color "#a5e9df" bold True
                        fixed:
                            xysize (294, 148)
                            if FileLoadable(actual_slot, page=save_page):
                                add FileScreenshot(actual_slot, page=save_page) xysize (294, 148)
                            else:
                                add Solid("#101a29")
                                text "VAZIO" xalign 0.5 yalign 0.5 size 19 color "#8293a8" bold True
                        text FileTime(actual_slot, page=save_page, format="%d/%m/%Y · %H:%M", empty="Sem save") size 13 color "#c0ccda"
                        if mode == "save" and display_slot != 1:
                            textbutton "APAGAR SAVE" action FileDelete(actual_slot) style "delete_save_button" xalign 1.0

screen preferences():
    use game_menu("CONFIGURAÇÕES"):
        vbox:
            spacing 22
            text "ÁUDIO" size 16 color "#8ad8d0" bold True
            hbox:
                spacing 18
                text "Volume geral" size 18 color "#f0f2f7" yalign 0.5
                bar value Preference("main volume") xsize 480
            hbox:
                spacing 18
                text "Música" size 18 color "#f0f2f7" yalign 0.5
                bar value Preference("music volume") xsize 480
            hbox:
                spacing 18
                text "Efeitos" size 18 color "#f0f2f7" yalign 0.5
                bar value Preference("sound volume") xsize 480
            text "LEITURA" size 16 color "#8ad8d0" bold True
            hbox:
                spacing 18
                text "Velocidade do texto" size 18 color "#f0f2f7" yalign 0.5
                bar value Preference("text speed") xsize 480
            textbutton ("Avanço automático: ligado" if _preferences.afm_enable else "Avanço automático: desligado") action Preference("auto-forward", "toggle") style "small_utility_button"
            text "TELA" size 16 color "#8ad8d0" bold True
            hbox:
                spacing 12
                textbutton ("Modo janela · ativo" if not _preferences.fullscreen else "Modo janela") action Preference("display", "window") style "small_utility_button"
                textbutton ("Tela cheia · ativa" if _preferences.fullscreen else "Tela cheia") action Preference("display", "fullscreen") style "small_utility_button"
            text "ACESSIBILIDADE E ANIMAÇÕES" size 16 color "#8ad8d0" bold True
            textbutton ("Reduzir anima\u00e7\u00f5es: ligado" if persistent.reduce_motion else "Reduzir anima\u00e7\u00f5es: desligado") action ToggleField(persistent, "reduce_motion") style "small_utility_button"
            text "Configurações padrão do Ren’Py; volume é configurável mesmo sem áudio nesta versão." size 14 color "#8598ae"

screen about():
    use game_menu("CRÉDITOS"):
        vbox:
            spacing 13
            text "ENTRE LINHAS · VERSÃO 0.1" size 23 color "#f0f2f7" bold True
            text "Visual novel de convivência e terror psicológico em desenvolvimento." size 18 color "#c8d2df"
            text "Arte, locais, nomes e conceito do trabalho permanecem provisórios." size 16 color "#9cacbf"
            text "Projeto preparado em Ren’Py. Sem acesso a arquivos ou dispositivos externos." size 15 color "#9cacbf"

screen confirm(message, yes_action, no_action):
    modal True
    zorder 500
    add Solid("#050914cc")
    frame:
        xalign 0.5 yalign 0.5 xsize 650
        background Solid("#1b293b")
        padding (30, 25)
        vbox:
            spacing 20
            text message size 22 color "#f0f2f7" xalign 0.5 text_align 0.5
            hbox:
                xalign 0.5 spacing 20
                textbutton "SIM" action yes_action style "small_utility_button"
                textbutton "CANCELAR" action no_action style "small_utility_button"

style menu_button:
    xsize 410
    padding (18, 12)
    background Solid("#25364b")
    hover_background Solid("#34536a")
    color "#dce8f1"
    hover_color "#ffffff"
    size 19
    xalign 0.5

style small_utility_button:
    padding (11, 7)
    background Solid("#21344a")
    hover_background Solid("#31526a")
    color "#d5e3ed"
    hover_color "#ffffff"
    size 15

style options_button:
    padding (8, 6)
    background Frame("images/ui/options_button.png", 20, 20)
    hover_background Frame("images/ui/options_button_hover.png", 20, 20)
    color "#ffffff"
    hover_color "#ffffff"
    size 24
    bold True

style dialogue_quick_button:
    padding (5, 3)
    background Solid("#16131dcc")
    hover_background Solid("#49375fdd")
    color UI_VIOLET_LIGHT
    hover_color "#ffffff"
    size 12

style menu_back_button:
    padding (15, 9)
    background Solid("#263b50")
    hover_background Solid("#3a5870")
    color "#e0eeeF"
    hover_color "#ffffff"
    size 16

style delete_save_button:
    padding (8, 4)
    background Solid("#4a2c3b")
    hover_background Solid("#71384a")
    color "#f3dce2"
    hover_color "#ffffff"
    size 12

style phone_nav_button:
    xfill True
    padding (10, 9)
    background Solid("#1b3047")
    hover_background Solid("#2d5068")
    color "#e2ebf2"
    hover_color "#ffffff"
    size 17

style conversation_button:
    xfill True
    padding (9, 10)
    background Solid("#19283a")
    hover_background Solid("#263c53")
    color "#d8e5ed"
    hover_color "#ffffff"
    size 15

style inline_action_button:
    padding (9, 5)
    background Solid("#23536b")
    hover_background Solid("#36728a")
    color "#ecf5f7"
    hover_color "#ffffff"
    size 16

style reply_button:
    padding (8, 7)
    background Solid("#244258")
    hover_background Solid("#356780")
    color "#eaf3f4"
    hover_color "#ffffff"
    size 14

style track_button:
    xfill True
    padding (8, 6)
    background Solid("#19283a")
    hover_background Solid("#263b52")
    color "#e2eaf1"
    hover_color "#ffffff"
    size 16

style choice_button:
    xmaximum 850
    xminimum 600
    padding (17, 12)
    background Frame("images/ui/dialogue_box.png", 26, 26)
    hover_background Solid("#674e82e8")
    color UI_TEXT
    hover_color "#ffffff"
    size 21

style phone_back_button:
    xsize 27
    ysize 25
    padding (1, 0)
    background Solid("#11132188")
    hover_background Solid("#6d5b89bb")
    color "#ffffff"
    hover_color "#ffffff"
    size 21

style phone_close_button:
    xsize 30
    ysize 26
    padding (0, 0)
    background Solid("#15132388")
    hover_background Solid("#8a5b98dd")
    font MSG_UI_CONFIG["font"]
    color "#ffffff"
    hover_color "#ffffff"
    size 24

style phone_external_close_button:
    xsize 48
    ysize 42
    padding (0, 0)
    background Solid("#151323cc")
    hover_background Solid("#8a5b98ee")
    color "#ffffff"
    hover_color "#ffffff"
    size 18

style phone_external_close_button_text:
    size 18
    color "#ffffff"
    hover_color "#ffffff"

style phone_outer_tool_button:
    padding (8, 4)
    background Solid("#151323bb")
    hover_background Solid("#39324eee")
    color "#eeeaf5"
    hover_color "#ffffff"
    size 12

style phone_outer_tool_button_text:
    size 12
    color "#eeeaf5"
    hover_color "#ffffff"

style phone_inline_button:
    padding (4, 3)
    background Solid("#39324e")
    hover_background Solid("#63527b")
    color "#f8f1ff"
    hover_color "#ffffff"
    size 8

style phone_inline_button_text:
    size 9
    color "#f8f1ff"
    hover_color "#ffffff"

style phone_track_button:
    xfill True
    padding (5, 4)
    background Solid("#27263a")
    hover_background Solid("#514265")
    color "#eee7f4"
    hover_color "#ffffff"
    size 9

