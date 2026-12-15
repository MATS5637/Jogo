## Fluxo curto de regressão da escolha de rota e dos três aplicativos.
## Execute no SDK: python.exe renpy.py <projeto> test routes_and_phone
init python:
    _test.timeout = 20.0

testcase route_blonde:
    click text "NOVO JOGO"
    skip until screen "choice" timeout 30.0
    click text "Perguntar à garota loira sobre o caderno"
    skip until screen "phone" timeout 30.0
    assert eval affection_blonde == 1
    assert eval affection_popular == 0 and affection_gothic == 0
    click id "phone_msg"
    assert eval phone_app == "MSG"
    assert eval phone_tab == "group"
    click id "phone_gallery"
    assert eval phone_app == "Galeria"
    click text "Caderno aberto"
    assert eval gallery_selection == 0
    click text "‹ Todas as imagens"
    click id "phone_music"
    assert eval phone_app == "Músicas"
    click id "phone_close" until not screen "phone"
    advance until screen "choice" timeout 30.0
    assert screen "choice"
    click text "Acompanhar a garota loira até a saída"
    assert eval route_choice == "blonde"
    skip until label "act_a_saturday" timeout 30.0
    assert eval affection_blonde == 2

testcase route_popular:
    run MainMenu(confirm=False)
    click text "NOVO JOGO"
    skip until screen "choice" timeout 30.0
    click text "Agradecer à garota popular por organizar o grupo"
    skip until screen "phone" timeout 30.0
    click id "phone_close" until not screen "phone"
    advance until screen "choice" timeout 30.0
    assert screen "choice"
    click text "Ajudar a garota popular a registrar o grupo"
    assert eval route_choice == "popular"
    skip until label "act_a_saturday" timeout 30.0
    assert eval affection_popular == 2

testcase route_gothic:
    run MainMenu(confirm=False)
    click text "NOVO JOGO"
    skip until screen "choice" timeout 30.0
    click text "Perguntar à garota gótica que jogo está ouvindo"
    skip until screen "phone" timeout 30.0
    click id "phone_close" until not screen "phone"
    advance until screen "choice" timeout 30.0
    assert screen "choice"
    click text "Perguntar à garota gótica sobre a música"
    assert eval route_choice == "gothic"
    skip until label "act_a_saturday" timeout 30.0
    assert eval affection_gothic == 2

testcase scene_layouts_load:
    click text "NOVO JOGO"
    type "TesteLayout"
    keysym "K_RETURN"
    skip until screen "cast_portraits" timeout 30.0
    assert eval "blonde" in SCENE_SPRITES and "popular" in SCENE_SPRITES and "gothic" in SCENE_SPRITES
    assert eval scene_layout(["blonde", "popular", "gothic"])["blonde"]["visible"]
    assert eval scene_layout(["blonde", "popular", "gothic"])["blonde"]["x"] == SCENE_LAYOUTS.get(scene_context(["blonde", "popular", "gothic"]), {}).get("blonde", {}).get("x", 0.20)
    assert eval scene_layout(["blonde"])["blonde"]["x"] == SCENE_LAYOUTS.get("blonde", {}).get("blonde", {}).get("x", 0.65)

testcase title_menu_keyboard_navigation:
    assert screen "main_menu"
    assert eval _preferences.self_voicing == False
    screenshot "title-menu.png"
    keysym "s"
    assert eval renpy.get_screen("main_menu").scope.get("selected_menu") == 1
    keysym "w"
    assert eval renpy.get_screen("main_menu").scope.get("selected_menu") == 0
    click id "main_menu_item_4"
    assert screen "about"
    click id "game_menu_back"
    assert not screen "about"
    keysym "K_ESCAPE"
    assert screen "main_menu"
    click text "CARREGAR"
    assert screen "load"
    click id "game_menu_back"
    assert not screen "load"
    assert screen "main_menu"
    click id "main_menu_item_3"
    assert screen "preferences"
    click id "game_menu_back"
    assert not screen "preferences"
    assert screen "main_menu"
    click id "main_menu_item_3"
    assert screen "preferences"
    keysym "K_ESCAPE"
    assert not screen "preferences"
    assert screen "main_menu"

testcase title_menu_arrow_navigation:
    assert screen "main_menu"
    keysym "K_DOWN" repeat 4
    keysym "K_RETURN"
    assert screen "about"
    keysym "K_ESCAPE"
    assert screen "main_menu"

testcase title_menu_space_confirmation:
    assert screen "main_menu"
    keysym "K_DOWN" repeat 3
    keysym "K_SPACE"
    assert screen "preferences"
    keysym "K_ESCAPE"
    assert screen "main_menu"

