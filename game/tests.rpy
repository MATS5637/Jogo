## Tests for the saveable messaging system.
init python:
    _test.timeout = 20.0

testcase messaging_contacts_and_tutorial:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_added_contacts = []
    $ messaging_session_state = {}
    $ messaging_active_session = None
    $ messaging_tutorial_done = False
    $ affection_blonde = 4
    $ affection_popular = 3
    $ affection_gothic = 2
    $ protagonist_tone = 7
    $ messaging_initialize()
    assert eval messaging_contacts == ["popular", "group", "mother", "friend"]
    assert eval "blonde" not in messaging_contacts and "gothic" not in messaging_contacts
    assert eval len(messaging_history["group"]) >= 3
    assert eval all(item["own"] for item in messaging_history["mother"] + messaging_history["friend"])
    assert eval len(PHONE_CONTACT_INFO["blonde"]["number"]) > 0 and len(PHONE_CONTACT_INFO["gothic"]["number"]) > 0
    $ messaging_add_contact("blonde")
    $ messaging_add_contact("gothic")
    assert eval "blonde" in messaging_contacts and "gothic" in messaging_contacts
    $ messaging_begin_tutorial()
    assert eval len(messaging_current_round()["choices"]) == 3
    $ messaging_submit_choice(0)
    assert eval messaging_tutorial_done
    assert eval (affection_blonde, affection_popular, affection_gothic) == (4, 3, 2)
    assert eval protagonist_tone == 7

testcase messaging_six_round_route:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ affection_blonde = 0
    $ affection_popular = 0
    $ affection_gothic = 0
    $ protagonist_tone = 9
    $ messaging_initialize()
    $ messaging_unlock_session("friday_night")
    assert eval len(messaging_current_round()["choices"]) == 3
    assert eval len(PHONE_MESSAGE_SESSIONS["friday_night"]["rounds"]) == 6
    $ messaging_submit_choice(0)
    assert eval len(messaging_current_round()["choices"]) == 3
    $ messaging_submit_choice(0)
    $ messaging_submit_choice(0)
    $ messaging_submit_choice(0)
    $ messaging_submit_choice(0)
    $ messaging_submit_choice(0)
    assert eval messaging_session_state["friday_night"]["complete"]
    assert eval route_choice == "blonde"
    assert eval len([item for item in messaging_history["group"] if item["own"]]) == 6
    assert eval protagonist_tone == 9
    assert eval "blonde" not in messaging_contacts and "blonde" in messaging_history

testcase messaging_resume_and_future_hooks:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ route_choice = "popular"
    $ messaging_initialize()
    $ messaging_unlock_session("saturday_night")
    assert eval len(messaging_current_round()["choices"]) == 3
    $ messaging_submit_choice(1)
    $ messaging_active_session = None
    $ messaging_unlock_session("saturday_night")
    assert eval messaging_session_state["saturday_night"]["round"] == 1
    assert eval messaging_current_round() is not None
    assert eval messaging_schedule_hook("tuesday_night")
    assert eval len(messaging_current_round()["choices"]) == 3
    assert eval not messaging_schedule_hook("sunday_morning")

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

testcase phone_home_and_messages_render:
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_active_session = None
    $ messaging_tutorial_done = False
    $ messaging_selected_conversation = "list"
    $ phone_nav = ["home"]
    $ phone_chat_atual = None
    $ phone_opened = False
    $ phone_launch()
    run Call("phone_overlay_flow")
    assert screen "phone"
    assert eval phone_nav == ["home"]
    pause 0.6
    screenshot "phone-home.png"
    click id "phone_msg"
    assert eval phone_app == "MSG"
    assert eval phone_nav == ["home", "messages"]
    screenshot "phone-messages.png"
    click id "messaging_open_group"
    screenshot "phone-tutorial.png"
    assert eval messaging_selected_conversation == "group"
    assert eval phone_nav == ["home", "messages", "chat"]
    assert eval len(messaging_current_round()["choices"]) == 3
    keysym "K_ESCAPE"
    assert eval phone_nav[-1] == "messages"
    click id "messaging_open_group"
    assert eval phone_nav[-1] == "chat"
    assert eval "blonde" not in messaging_contacts and "gothic" not in messaging_contacts
    click id "msg_group_details"
    assert eval phone_nav[-1] == "group_details"
    assert eval phone_nav[-2] == "chat" and phone_chat_atual == "group"
    click id "msg_add_blonde"
    click id "msg_add_gothic"
    assert eval "blonde" in messaging_contacts and "gothic" in messaging_contacts
    click id "phone_back"
    assert eval phone_nav[-1] == "chat"
    click id "phone_back"
    assert eval phone_nav[-1] == "messages"
    assert eval len(messaging_current_round()["choices"]) == 3
    click id "messaging_open_blonde"
    assert eval messaging_selected_conversation == "blonde"
    click id "phone_back"
    click id "messaging_open_group"
    screenshot "phone-tutorial.png"
    $ affection_blonde = 4
    $ affection_popular = 3
    $ affection_gothic = 2
    $ protagonist_tone = 7
    click id "message_choice_0"
    assert eval messaging_tutorial_done
    assert eval (affection_blonde, affection_popular, affection_gothic, protagonist_tone) == (4, 3, 2, 7)
    click id "phone_back"
    click id "phone_back"
    assert eval phone_nav == ["home"]
    click id "phone_gallery"
    assert eval phone_nav[-1] == "Galeria"
    click id "phone_back"
    assert eval phone_nav == ["home"]
    keysym "K_ESCAPE"
    assert not screen "phone"

testcase phone_external_close:
    $ phone_launch()
    run Call("phone_overlay_flow")
    assert screen "phone"
    pause 0.6
    click id "phone_external_close"
    assert eval not phone_opened
    assert not screen "phone"



