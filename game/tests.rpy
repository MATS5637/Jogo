## Tests for the saveable messaging system.
init python:
    _test.timeout = 20.0

    def test_submit_choice(option_index, session_id=None):
        test_drain_pending()
        accepted = messaging_submit_choice(option_index, session_id)
        if accepted:
            test_drain_pending()
        return accepted

    def test_drain_pending(session_id=None):
        steps = 0
        while messaging_pending_delivery and steps < 100 and (session_id is None or session_id in messaging_pending_delivery):
            current_id = session_id or next(iter(messaging_pending_delivery))
            pending = messaging_pending_delivery[current_id]
            if pending.get("current") is None:
                messaging_tick_pending()
                pending = messaging_pending_delivery.get(current_id)
                if pending is None:
                    steps += 1
                    continue
            pending["remaining"] = 0
            messaging_deliver_pending(current_id)
            steps += 1
        return steps

    def test_pause_messaging_clock():
        store.messaging_delivery_paused = True

    def test_resume_messaging_clock():
        store.messaging_delivery_paused = False

    def test_phone_viewport_fits(widget_id):
        viewport = renpy.get_displayable("phone", widget_id)
        if viewport is None:
            return False
        _, _, screen_width, _ = PHONE_VISUAL["screen_rect"]
        phone_width = int(config.screen_width * screen_width) + 16
        allowed_width = phone_width - msg_px(phone_width, "screen_inset_left") - msg_px(phone_width, "screen_inset_right")
        return viewport.width <= allowed_width and viewport.xadjustment.range == 0

testcase messaging_contacts_and_tutorial:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_added_contacts = []
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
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
    $ test_submit_choice(0)
    assert eval messaging_tutorial_done
    assert eval (affection_blonde, affection_popular, affection_gothic) == (4, 3, 2)
    assert eval protagonist_tone == 7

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
    assert eval renpy.get_displayable("preferences", "game_menu_content") is not None
    click id "main_menu_item_0"
    assert screen "preferences"
    keysym "K_ESCAPE"
    assert screen "main_menu"

testcase messaging_six_round_route:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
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
    $ test_submit_choice(0)
    assert eval len(messaging_current_round()["choices"]) == 3
    $ test_submit_choice(0)
    $ test_submit_choice(0)
    $ test_submit_choice(0)
    $ test_submit_choice(0)
    $ test_submit_choice(0)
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
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ route_choice = "popular"
    $ messaging_initialize()
    $ messaging_unlock_session("saturday_night")
    assert eval len(messaging_current_round()["choices"]) == 3
    $ test_submit_choice(0)
    $ messaging_active_session = None
    $ messaging_unlock_session("saturday_night")
    assert eval messaging_session_state["saturday_night"]["round"] == 1
    assert eval messaging_current_round() is not None
    assert eval messaging_schedule_hook("tuesday_night")
    assert eval len(messaging_current_round()["choices"]) == 3
    assert eval not messaging_schedule_hook("sunday_morning")

testcase messaging_private_threads_and_affinity:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_active_window = None
    $ messaging_added_contacts = []
    $ messaging_tutorial_done = True
    $ route_choice = "popular"
    $ affection_blonde = 0
    $ affection_popular = 0
    $ affection_gothic = 0
    $ protagonist_tone = 11
    $ messaging_initialize()
    assert eval "popular" in messaging_contacts and "group" in messaging_contacts
    assert eval "blonde" not in messaging_contacts and "gothic" not in messaging_contacts
    assert eval messaging_add_contact("blonde") is None
    $ messaging_add_contact("gothic")
    assert eval "blonde" in messaging_contacts and "gothic" in messaging_contacts
    assert eval messaging_schedule_hook("tuesday_night")
    $ phone_opened = True
    $ phone_nav = ["home", "messages", "chat"]
    $ phone_chat_atual = "blonde"
    $ messaging_select_conversation("blonde")
    assert eval messaging_active_session == "tuesday_private_blonde"
    assert eval len(messaging_current_round()["choices"]) == 3
    $ test_submit_choice(0)
    assert eval messaging_session_state["tuesday_private_blonde"]["round"] == 1
    assert eval (affection_blonde, affection_popular, affection_gothic) == (2, 0, 0)
    assert eval protagonist_tone == 11
    $ blonde_history_count = len(messaging_history["blonde"])
    $ messaging_select_conversation("group")
    assert eval messaging_active_session == "tuesday_night"
    $ test_submit_choice(0)
    assert eval messaging_session_state["tuesday_private_blonde"]["round"] == 1
    assert eval affection_popular == 2 and affection_gothic == 0
    $ messaging_select_conversation("blonde")
    assert eval messaging_session_state["tuesday_private_blonde"]["round"] == 1
    assert eval len(messaging_history["blonde"]) == blonde_history_count
    assert eval "presta atenção" in str(PHONE_PRIVATE_SESSIONS["thursday_private_popular"])
    $ messaging_unlock_session("thursday_private_popular")
    $ messaging_select_conversation("popular")
    assert eval messaging_active_session == "thursday_private_popular"
    $ test_submit_choice(0)
    assert eval messaging_session_state["thursday_private_popular"]["round"] == 1
    assert eval affection_blonde == 2
    assert eval affection_popular == 4
    assert eval affection_gothic == 0
    $ messaging_unlock_session("next_friday_private_gothic")
    $ messaging_select_conversation("gothic")
    $ test_submit_choice(0)
    assert eval (affection_blonde, affection_popular, affection_gothic) == (2, 4, 2)
    assert eval protagonist_tone == 11
    assert eval messaging_history["blonde"] != messaging_history["popular"]
    assert eval messaging_history["popular"] != messaging_history["gothic"]
    $ messaging_contacts.remove("gothic")
    $ messaging_added_contacts.remove("gothic")
    $ messaging_append("gothic", "Rei", "Achei um jogo curto para o fim de semana.")
    assert eval "gothic" in messaging_history and "gothic" not in messaging_contacts
    $ messaging_select_conversation("gothic")
    assert eval messaging_selected_conversation == "gothic"
    $ messaging_add_contact("gothic")
    assert eval "gothic" in messaging_contacts

testcase messaging_order_clock_and_unread:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_activity = {}
    $ messaging_activity_counter = 0
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_active_window = None
    $ messaging_tutorial_done = True
    $ phone_opened = True
    $ phone_nav = ["home", "messages", "chat"]
    $ phone_chat_atual = "group"
    $ messaging_initialize()
    assert eval unread_messages == sum(messaging_unread.values()) == 5
    $ messaging_select_conversation("group")
    $ messaging_append("group", "Rei", "Mensagem recebida enquanto o chat está aberto.")
    assert eval messaging_unread["group"] == 0
    $ messaging_append("popular", "Akari", "Uma mensagem nova fora do chat aberto.")
    assert eval messaging_unread["popular"] == 3 and unread_messages == sum(messaging_unread.values())
    $ messaging_selected_conversation = "list"
    assert eval messaging_unread["group"] == 0
    assert eval messaging_sorted_conversations()[0] == "popular"
    assert eval len(messaging_preview("popular")) <= 22
    $ messaging_select_conversation("popular")
    assert eval messaging_unread["popular"] == 0 and unread_messages == sum(messaging_unread.values())
    $ messaging_append("popular", "Teste", "Mensagem enviada", own=True)
    assert eval unread_messages == sum(messaging_unread.values())
    $ messaging_unlocked_sessions = []
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_active_session = None
    $ messaging_active_window = None
    $ messaging_schedule_hook("friday_night")
    $ test_drain_pending("friday_night")
    assert eval messaging_history["group"][-1]["time"] == "21:08"
    $ first_time = messaging_history["group"][-1]["time"]
    $ test_submit_choice(0)
    assert eval messaging_history["group"][-2]["time"] > first_time
    assert eval messaging_history["group"][-1]["time"] > messaging_history["group"][-2]["time"]
    assert eval messaging_narrative_time.startswith("21:")

testcase messaging_sessions_windows_and_legacy_migration:
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_active_window = None
    $ messaging_tutorial_done = True
    $ messaging_initialize()
    assert eval len(PHONE_PRIVATE_SESSIONS["tuesday_private_blonde"]["rounds"]) == 5
    assert eval len(PHONE_PRIVATE_SESSIONS["thursday_private_popular"]["rounds"]) == 5
    assert eval len(PHONE_PRIVATE_SESSIONS["next_friday_private_gothic"]["rounds"]) == 5
    assert eval messaging_schedule_hook("friday_night") and "friday_night" in messaging_unlocked_sessions
    assert eval not messaging_window_complete("friday_night")
    $ phone_available = False
    assert eval messaging_schedule_hook("saturday_night") and "saturday_night" in messaging_unlocked_sessions
    assert eval not messaging_window_complete("saturday_night")
    $ phone_available = False
    assert eval messaging_schedule_hook("tuesday_night") and all(item in messaging_unlocked_sessions for item in PHONE_SESSION_WINDOWS["tuesday_night"])
    assert eval not messaging_window_complete("tuesday_night")
    $ history_lengths = {key: len(value) for key, value in messaging_history.items()}
    $ messaging_schedule_hook("tuesday_night")
    assert eval {key: len(value) for key, value in messaging_history.items()} == history_lengths
    $ phone_available = False
    assert eval messaging_schedule_hook("thursday_night") and all(item in messaging_unlocked_sessions for item in PHONE_SESSION_WINDOWS["thursday_night"])
    assert eval not messaging_window_complete("thursday_night")
    $ phone_available = False
    assert eval messaging_schedule_hook("next_friday_night") and all(item in messaging_unlocked_sessions for item in PHONE_SESSION_WINDOWS["next_friday_night"])
    assert eval not messaging_window_complete("next_friday_night")
    $ phone_available = False
    assert eval messaging_schedule_hook("next_saturday_night") and "next_saturday_night" in messaging_unlocked_sessions
    assert eval not messaging_window_complete("next_saturday_night")
    assert eval not messaging_schedule_hook("sunday_morning")
    assert eval not phone_available
    $ messaging_session_state = {"tuesday_private_blonde": {"round": 1, "seeded": ["tuesday_private_blonde:0"], "complete": False, "score": {"blonde": 2}}}
    $ messaging_activity = {}
    $ messaging_activity_counter = 0
    $ messaging_unread = {"group": -2}
    $ messaging_migrate_state()
    assert eval messaging_session_state["tuesday_private_blonde"]["round"] == 1
    assert eval messaging_session_state["tuesday_private_blonde"]["score"] == {"blonde": 2, "popular": 0, "gothic": 0}
    assert eval messaging_unread["group"] == 0 and unread_messages == sum(messaging_unread.values())

testcase messaging_route_outcomes_and_tie_break:
    $ protagonist_name = "Teste"
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ messaging_initialize()
    $ messaging_session_state["friday_night"] = {"round": 6, "seeded": [], "complete": False, "score": {"blonde": 5, "popular": 0, "gothic": 0}, "last_choice": 0}
    $ messaging_finish_friday()
    assert eval route_choice == "blonde"
    $ route_choice = None
    $ messaging_session_state["friday_night"] = {"round": 6, "seeded": [], "complete": False, "score": {"blonde": 0, "popular": 5, "gothic": 0}, "last_choice": 1}
    $ messaging_finish_friday()
    assert eval route_choice == "popular"
    $ route_choice = None
    $ messaging_session_state["friday_night"] = {"round": 6, "seeded": [], "complete": False, "score": {"blonde": 0, "popular": 0, "gothic": 5}, "last_choice": 2}
    $ messaging_finish_friday()
    assert eval route_choice == "gothic"
    $ route_choice = None
    $ messaging_session_state["friday_night"] = {"round": 6, "seeded": [], "complete": False, "score": {"blonde": 5, "popular": 5, "gothic": 5}, "last_choice": 2}
    $ messaging_finish_friday()
    assert eval route_choice == "gothic"
    assert eval messaging_session_state["friday_night"]["complete"]

testcase phone_home_and_messages_render:
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ unread_messages = 0
    $ messaging_added_contacts = []
    $ messaging_unlocked_sessions = []
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_active_session = None
    $ messaging_active_window = None
    $ messaging_activity = {}
    $ messaging_activity_counter = 0
    $ messaging_narrative_time = "09:17"
    $ messaging_tutorial_done = False
    $ messaging_selected_conversation = "list"
    $ phone_available = False
    $ phone_used_today = False
    $ story_day = "sexta-feira"
    $ phone_nav = ["home"]
    $ phone_chat_atual = None
    $ phone_opened = False
    $ phone_launch()
    run Call("phone_overlay_flow")
    assert screen "phone"
    assert eval phone_nav == ["home"]
    pause 0.6
    screenshot "phone-home.png"
    click id "phone_settings"
    assert eval phone_nav[-1] == "Configura\u00e7\u00f5es"
    assert eval renpy.get_displayable("phone", "phone_setting_main_volume") is not None
    click id "phone_back"
    assert eval phone_nav == ["home"]
    click id "phone_msg"
    assert eval phone_app == "MSG"
    assert eval phone_nav == ["home", "messages"]
    assert eval test_phone_viewport_fits("messaging_list_view")
    screenshot "phone-messages.png"
    click id "messaging_open_popular"
    screenshot "phone-chat-private.png"
    click id "phone_back"
    click id "messaging_open_group"
    pause 0.2
    assert eval messaging_pending_delivery["tutorial"]["current"]["sender"] == "Akari"
    screenshot "phone-chat-typing.png"
    $ test_drain_pending("tutorial")
    $ renpy.restart_interaction()
    screenshot "phone-tutorial.png"
    assert eval messaging_selected_conversation == "group"
    assert eval phone_nav == ["home", "messages", "chat"]
    assert eval len(messaging_current_round()["choices"]) == 3
    assert eval test_phone_viewport_fits("messaging_history_view")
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
    $ test_drain_pending("tutorial")
    $ renpy.restart_interaction()
    screenshot "phone-tutorial.png"
    $ affection_blonde = 4
    $ affection_popular = 3
    $ affection_gothic = 2
    $ protagonist_tone = 7
    click id "message_choice_0"
    assert eval bool(messaging_pending_delivery)
    $ test_drain_pending("tutorial")
    assert eval not messaging_pending_delivery
    assert eval messaging_tutorial_done
    assert eval messaging_tutorial_done
    assert eval (affection_blonde, affection_popular, affection_gothic, protagonist_tone) == (4, 3, 2, 7)
    $ phone_close()
    $ renpy.hide_screen("phone")

testcase phone_external_close:
    $ phone_launch()
    run Call("phone_overlay_flow")
    assert screen "phone"
    pause 0.6
    click id "phone_external_close"
    assert eval not phone_opened
    assert not screen "phone"

testcase scene_layouts_load:
    assert eval "blonde" in SCENE_SPRITES and "popular" in SCENE_SPRITES and "gothic" in SCENE_SPRITES
    assert eval scene_layout(["blonde", "popular", "gothic"])["blonde"]["visible"]
    assert eval scene_layout(["blonde", "popular", "gothic"])["blonde"]["x"] == SCENE_LAYOUTS.get(scene_context(["blonde", "popular", "gothic"]), {}).get("blonde", {}).get("x", 0.20)
    assert eval scene_layout(["blonde"])["blonde"]["x"] == SCENE_LAYOUTS.get("blonde", {}).get("blonde", {}).get("x", 0.65)




testcase scene_speaker_order_and_saturday_routes:
    $ layout = scene_layout(["blonde", "popular", "gothic"])
    $ scene_character_callback("popular")("show")
    assert eval scene_speaking_person == "popular"
    $ scene_character_callback(None)("show")
    assert eval scene_speaking_person is None
    assert eval scene_draw_order(["blonde", "popular", "gothic"], layout, "popular")[-1] == "popular"
    assert eval scene_draw_order(["blonde", "popular", "gothic"], layout, "blonde")[-1] == "blonde"
    assert eval scene_draw_order(["blonde", "popular", "gothic"], layout, "gothic")[-1] == "gothic"
    assert eval scene_draw_order(["blonde", "popular", "gothic"], layout, None) == sorted(["blonde", "popular", "gothic"], key=lambda key: layout[key]["z"])
    assert eval act_a_saturday_route("blonde") == ("library", "blonde")
    assert eval act_a_saturday_route("popular") == ("shop", "popular")
    assert eval act_a_saturday_route("gothic") == ("game_shop", "gothic")
    assert eval len(act_a_saturday_route("gothic")) == 2
    assert eval all(len(act_a_saturday_route(route)) == 2 for route in ("blonde", "popular", "gothic"))

testcase messaging_pending_delivery_and_round_counts:
    $ test_pause_messaging_clock()
    assert eval messaging_delivery_paused
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ messaging_initialize()
    assert eval len(PHONE_MESSAGE_SESSIONS["friday_night"]["rounds"]) == 6
    assert eval len(PHONE_MESSAGE_SESSIONS["tuesday_night"]["rounds"]) == 5
    assert eval len(PHONE_MESSAGE_SESSIONS["thursday_night"]["rounds"]) == 5
    assert eval len(PHONE_MESSAGE_SESSIONS["next_friday_night"]["rounds"]) == 5
    assert eval len(PHONE_MESSAGE_SESSIONS["saturday_night"]["rounds"]) == 5
    assert eval len(PHONE_MESSAGE_SESSIONS["next_saturday_night"]["rounds"]) == 5
    assert eval len(PHONE_ROUTE_PRIVATE_ROUNDS["saturday_night"]["blonde"]) == 5
    assert eval all(len(choice[0].split()) == 1 for data in list(PHONE_MESSAGE_SESSIONS.values()) + list(PHONE_PRIVATE_SESSIONS.values()) for round_data in data["rounds"] for choice in round_data["choices"])
    assert eval all(len(choice[0].split()) == 1 for routes in PHONE_ROUTE_PRIVATE_ROUNDS.values() for rounds in routes.values() for round_data in rounds for choice in round_data["choices"])
    assert eval messaging_typing_delay("Oi.") == 0.87
    assert eval messaging_typing_delay("x" * 200) == 3.0
    $ messaging_unlock_session("friday_night")
    $ test_drain_pending("friday_night")
    $ before = len(messaging_history["group"])
    $ original_round = messaging_current_round()
    $ sent_message = original_round["choices"][0][1]
    $ reply_message = original_round["choices"][0][2]
    $ messaging_submit_choice(0)
    assert eval messaging_history["group"][-1]["own"]
    assert eval messaging_history["group"][-1]["text"] == sent_message
    assert eval len(messaging_history["group"]) == before + 1
    assert eval reply_message not in [item["text"] for item in messaging_history["group"]]
    assert eval bool(messaging_pending_delivery)
    assert eval messaging_submit_choice(1) is False
    assert eval len([item for item in messaging_history["group"] if item["own"]]) == 1
    $ test_drain_pending("friday_night")
    assert eval sum(1 for item in messaging_history["group"] if item["text"] == reply_message) == 1
    assert eval messaging_session_state["friday_night"]["round"] == 1
    assert eval not messaging_pending_delivery
    $ test_resume_messaging_clock()

testcase messaging_individual_serial_queue:
    $ test_pause_messaging_clock()
    assert eval messaging_delivery_paused
    $ messaging_initialized = False
    $ messaging_contacts = []
    $ messaging_history = {}
    $ messaging_unread = {}
    $ messaging_session_state = {}
    $ messaging_pending_delivery = {}
    $ messaging_unlocked_sessions = []
    $ messaging_active_session = None
    $ messaging_tutorial_done = True
    $ messaging_initialize()
    $ PHONE_MESSAGE_SESSIONS["queue_test"] = {"conversation": "group", "rounds": [{"incoming": [("Akari", "Primeira mensagem."), ("Akari", "Segunda mensagem."), ("Rei", "Terceira mensagem.")], "choices": [("Certo", "Minha resposta.", [("Akari", "Recebi."), ("Nanami", "Vou organizar."), ("Rei", "Sem foguete.")], (0, 0, 0))]}, {"incoming": [("Rei", "Próxima rodada.")], "choices": [("Certo", "Continuo.", "Rei: Vamos lá.", (0, 0, 0))]}]}
    $ phone_opened = False
    $ messaging_unlock_session("queue_test")
    assert eval len(messaging_pending_delivery["queue_test"]["messages"]) == 3
    $ delivery_snapshot = renpy.compat.pickle.dumps(messaging_pending_delivery)
    $ messaging_pending_delivery = renpy.compat.pickle.loads(delivery_snapshot)
    assert eval messaging_pending_delivery["queue_test"]["messages"][0]["sender"] == "Akari"
    assert eval len(messaging_history["group"]) == 3
    $ messaging_tick_pending()
    assert eval messaging_pending_delivery["queue_test"]["current"]["sender"] == "Akari"
    $ messaging_pending_delivery["queue_test"]["remaining"] = 0
    $ messaging_deliver_pending("queue_test")
    assert eval [item["text"] for item in messaging_history["group"]][-1] == "Primeira mensagem."
    assert eval messaging_pending_delivery["queue_test"]["current"] is None
    $ messaging_tick_pending()
    assert eval messaging_pending_delivery["queue_test"]["current"]["sender"] == "Akari"
    assert eval [item["sender"] for item in messaging_history["group"]][-1] == "Akari"
    $ test_drain_pending("queue_test")
    assert eval [item["text"] for item in messaging_history["group"]][-3:] == ["Primeira mensagem.", "Segunda mensagem.", "Terceira mensagem."]
    assert eval messaging_session_state["queue_test"]["round"] == 0
    $ messaging_submit_choice(0, "queue_test")
    assert eval messaging_history["group"][-1]["own"]
    assert eval messaging_session_state["queue_test"]["round"] == 0
    $ delivery_snapshot = renpy.compat.pickle.dumps(messaging_pending_delivery)
    $ messaging_pending_delivery = renpy.compat.pickle.loads(delivery_snapshot)
    assert eval len(messaging_pending_delivery["queue_test"]["messages"]) == 3
    $ test_drain_pending("queue_test")
    assert eval messaging_session_state["queue_test"]["round"] == 1
    assert eval all(text in [item["text"] for item in messaging_history["group"]] for text in ("Recebi.", "Vou organizar.", "Sem foguete.", "Próxima rodada."))
    assert eval [item["sender"] for item in messaging_history["group"] if item["text"] in ("Recebi.", "Vou organizar.", "Sem foguete.")] == ["Akari", "Nanami", "Rei"]
    assert eval messaging_history["group"][-1]["text"] == "Próxima rodada."
    $ PHONE_MESSAGE_SESSIONS.pop("queue_test")
    $ test_resume_messaging_clock()
