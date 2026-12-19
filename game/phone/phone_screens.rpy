screen phone_shortcut():
    if phone_opened and not renpy.get_screen("phone") and not renpy.get_screen("save") and not renpy.get_screen("load"):
        key "K_ESCAPE" action (Function(phone_back) if len(phone_nav) > 1 else [Function(phone_close), Hide("phone"), Return()])
    if phone_available:
        key "K_TAB" action [SetVariable("phone_used_today", True), Function(phone_launch), Call("phone_overlay_flow")]

screen quick_menu():
    if not main_menu and not renpy.get_screen("phone"):
        hbox:
            xalign 0.985
            yalign 0.985
            spacing 8
            if phone_available:
                textbutton ("CELULAR  [unread_messages]" if unread_messages > 0 else "CELULAR") action [SetVariable("phone_used_today", True), Function(phone_launch), Call("phone_overlay_flow")] style "small_utility_button"
            textbutton "SALVAR" action ShowMenu("save") style "small_utility_button"

transform phone_icon_hover:
    on hover:
        ease 0.1 zoom 1.05 matrixcolor BrightnessMatrix(0.12)
    on idle:
        ease 0.1 zoom 1.0 matrixcolor BrightnessMatrix(0.0)

screen phone():
    modal not phone_menu_open
    zorder 200
    if not phone_menu_open:
        key "K_ESCAPE" action (Function(phone_back) if len(phone_nav) > 1 else [Function(phone_close), Hide("phone"), Return()])
    $ sw, sh = config.screen_width, config.screen_height
    $ rx, ry, rw, rh = PHONE_VISUAL["screen_rect"]
    $ px, py = int(sw * rx) - 8, int(sh * ry) - 8
    $ pw, ph = int(sw * rw) + 16, int(sh * rh) + 16
    $ colors = PHONE_VISUAL["colors"]
    $ phone_page = phone_nav[-1] if phone_nav else "home"
    fixed:
        xysize (sw, sh)
        xalign 0.5 yalign 0.5
        add PHONE_VISUAL["background"] xysize (sw, sh)

        frame:
            xpos px ypos py
            xysize (pw, ph)
            padding (0, 0)
            background Solid(colors["ink"])
            if phone_page == "home":
                add PHONE_VISUAL["wallpaper"] xysize (pw, ph) fit "cover"
                add Solid("#08081255")
                use phone_home(pw, ph)
            else:
                vbox:
                    xfill True
                    yfill True
                    spacing 0
                    $ top_safe = int(ph * PHONE_VISUAL["home_layout"]["status_top"])
                    $ side_left = msg_px(pw, "screen_inset_left")
                    $ side_right = msg_px(pw, "screen_inset_right")
                    $ bottom_safe = msg_px(ph, "screen_inset_bottom")
                    $ status_h = int(ph * PHONE_VISUAL["home_layout"]["status_height"])
                    null height top_safe
                    fixed:
                        xfill True
                        ysize status_h
                        use phone_status_bar(pw, status_h)
                    if phone_page in ("messages", "chat", "group_details"):
                        frame:
                            xfill True
                            yfill True
                            padding (side_left, 0, side_right, bottom_safe)
                            background Solid(MSG_UI_CONFIG["colors"]["background"])
                            use messaging_app(pw - side_left - side_right, ph - top_safe - status_h - bottom_safe)
                    else:
                        vbox:
                            xfill True
                            yfill True
                            null height int(ph * 0.04)
                            hbox:
                                xfill True
                                ysize msg_px(ph, "header_height")
                                if len(phone_nav) > 1:
                                    textbutton "<" action [Function(phone_click_sound), Function(phone_back)] id "phone_back":
                                        xsize msg_px(pw, "header_button")
                                        xfill False
                                        yfill True
                                        padding (0, 0)
                                        background None
                                        hover_background None
                                        text_font MSG_UI_CONFIG["font"]
                                        text_size msg_font(pw, "title")
                                        text_color MSG_UI_CONFIG["colors"]["primary"]
                                        text_hover_color MSG_UI_CONFIG["colors"]["primary"]
                                text ("GALERIA" if phone_app == "Galeria" else ("M\u00daSICA" if phone_app == "M\u00fasicas" else ("CONFIGURA\u00c7\u00d5ES" if phone_app == "Configura\u00e7\u00f5es" else PHONE_VISUAL["texts"]["game_name"]))) size 12 color colors["text"] bold True xalign 0.5 yalign 0.5
                            frame:
                                xfill True
                                yfill True
                                background Solid("#101321ee")
                                padding (8, 6)
                                if phone_app == "Galeria":
                                    use gallery_app
                                elif phone_app == "M\u00fasicas":
                                    use music_app
                                elif phone_app == "Jogo":
                                    use simple_game
                                elif phone_app == "Configurações":
                                    use phone_settings_app

        add PHONE_VISUAL["frame"] xysize (sw, sh)
        add "images/phone/phone_hand_glow.png" xysize (sw, sh)
        textbutton "X" action [Function(phone_close), Hide("phone"), Return()] style "phone_external_close_button" id "phone_external_close":
            xpos 28
            ypos 28
        if len(phone_nav) > 1:
            hbox:
                xalign 0.99
                yalign 0.025
                spacing 6
                textbutton "SALVAR" action Call("phone_save_flow") style "phone_outer_tool_button" id "phone_save"
                textbutton "CARREGAR" action Call("phone_load_flow") style "phone_outer_tool_button" id "phone_load"
        use messaging_delivery_clock

screen phone_home(view_w, view_h):
    $ layout = PHONE_VISUAL["home_layout"]
    $ status_y = int(view_h * layout["status_top"])
    $ status_h = int(view_h * layout["status_height"])
    $ grid_x = int(view_w * layout["grid_left"])
    $ grid_y = int(view_h * layout["grid_top"])
    $ grid_w = int(view_w * layout["grid_width"])
    $ grid_h = int(view_h * layout["grid_height"])
    $ column_gap = int(view_w * layout["grid_column_gap"])
    $ row_gap = int(view_h * layout["grid_row_gap"])
    $ cell_w = (grid_w - 3 * column_gap) // 4
    $ cell_h = (grid_h - 2 * row_gap) // 3
    $ dock_x = int(view_w * layout["dock_left"])
    $ dock_y = int(view_h * layout["dock_top"])
    $ dock_w = int(view_w * layout["dock_width"])
    $ dock_h = int(view_h * layout["dock_height"])
    fixed:
        xfill True
        yfill True
        fixed:
            xpos 0 ypos status_y
            xysize (view_w, status_h)
            use phone_status_bar(view_w, status_h)
        vbox:
            xpos grid_x ypos grid_y
            xysize (grid_w, grid_h)
            spacing row_gap
            for row in range(3):
                hbox:
                    xfill True
                    ysize cell_h
                    spacing column_gap
                    for column in range(4):
                        $ title, icon = PHONE_VISUAL["decorative_apps"][row * 4 + column]
                        if title == "Configurações":
                            use settings_tile(title, icon, view_w, view_h, cell_w, cell_h)
                        else:
                            use decorative_tile(title, icon, view_w, view_h, cell_w, cell_h)
        frame:
            xpos dock_x ypos dock_y
            xysize (dock_w, dock_h)
            padding (int(view_w * 0.018), int(view_h * 0.008))
            background Frame(Solid(PHONE_VISUAL["colors"]["dock"]), int(view_w * 0.055), int(view_w * 0.055))
            hbox:
                xfill True
                yfill True
                spacing int(view_w * 0.008)
                for title, icon, app in PHONE_VISUAL["dock"]:
                    use app_tile(title, icon, app, view_w, view_h, True)

screen phone_status_bar(view_w, status_h):
    fixed:
        xfill True
        yfill True
        text messaging_status_time() xpos int(view_w * 0.060) yalign 0.5 size max(11, int(view_w * 0.036)) font MSG_UI_CONFIG["font"] color "#fff8ff" bold True
        hbox:
            xpos int(view_w * 0.945) xanchor 1.0 yalign 0.5
            spacing max(3, int(view_w * 0.014))
            fixed:
                xysize (int(view_w * 0.055), max(11, int(status_h * 0.48)))
                for i, bar_height in enumerate((4, 6, 9, 12)):
                    fixed:
                        xpos int(view_w * 0.009 * i)
                        xysize (max(2, int(view_w * 0.007)), max(11, int(status_h * 0.48)))
                        add Solid("#f8f1ff") xpos 0 yalign 1.0 xysize (max(2, int(view_w * 0.007)), min(bar_height, max(11, int(status_h * 0.48))) )
            text ")))" size max(9, int(view_w * 0.032)) font MSG_UI_CONFIG["font"] color "#fff8ff" bold True yalign 0.5
            fixed:
                xysize (max(18, int(view_w * 0.058)), max(10, int(status_h * 0.38)))
                $ battery_h = max(8, int(status_h * 0.34))
                $ battery_w = max(14, int(view_w * 0.046))
                add Solid("#f8f1ff") xpos 0 yalign 0.5 xysize (battery_w, battery_h)
                add Solid("#101321") xpos 1 ypos (status_h - battery_h) // 2 + 1 xysize (battery_w - 2, battery_h - 2)
                add Solid("#f8f1ff") xpos battery_w ypos (status_h - battery_h) // 2 + int(battery_h * 0.32) xysize (2, max(2, int(battery_h * 0.36)))
                add Solid("#f8f1ff") xpos 2 ypos (status_h - battery_h) // 2 + 2 xysize (battery_w - 4, battery_h - 4)
            text "100%" size max(9, int(view_w * 0.031)) font MSG_UI_CONFIG["font"] color "#fff8ff" bold True yalign 0.5

screen app_tile(title, icon, app, view_w, view_h, dock=False):
    $ icon_path = "images/phone/" + icon
    $ tile_icon_w = int(view_w * (0.145 if dock else 0.130))
    $ tile_icon_h = int(view_h * (0.076 if dock else 0.065))
    button:
        id ("phone_msg" if app == "MSG" else ("phone_gallery" if app == "Galeria" else ("phone_music" if app == "M\u00fasicas" else "phone_game")))
        xsize int(view_w * (0.205 if dock else 0.235))
        ysize int(view_h * (0.120 if dock else 0.120))
        background None
        hover_background None
        action [Function(phone_click_sound), Function(phone_open, "messages" if app == "MSG" else app)]
        vbox:
            xalign 0.5 yalign 0.5 spacing 2
            fixed:
                xysize (tile_icon_w, tile_icon_h)
                add icon_path xysize (tile_icon_w, tile_icon_h) at phone_icon_hover
                if app == "MSG" and unread_messages > 0:
                    frame:
                        xalign 1.0 yalign 0.0
                        background Solid("#d94d75")
                        padding (3, 1)
                        text "[unread_messages]" size 8 color "#ffffff" bold True
            text title size 8 color "#ffffff" xalign 0.5 outlines [(1, "#090813bb", 0, 0)]

screen decorative_tile(title, icon, view_w, view_h, cell_w, cell_h):
    $ icon_path = "images/phone/" + icon
    fixed:
        xysize (cell_w, cell_h)
        vbox:
            xalign 0.5 yalign 0.5 spacing 2
            add icon_path xysize (int(view_w * 0.130), int(view_h * 0.070)) at phone_icon_hover
            text title size 7 color "#fffaff" xalign 0.5 outlines [(1, "#090813dd", 0, 0)]

screen settings_tile(title, icon, view_w, view_h, cell_w, cell_h):
    $ icon_path = "images/phone/" + icon
    button:
        id "phone_settings"
        xysize (cell_w, cell_h)
        background None
        hover_background None
        action [Function(phone_click_sound), Function(phone_open, "Configurações")]
        vbox:
            xalign 0.5 yalign 0.5 spacing 2
            add icon_path xysize (int(view_w * 0.130), int(view_h * 0.070)) at phone_icon_hover
            text title size 7 color "#fffaff" xalign 0.5 outlines [(1, "#090813dd", 0, 0)]

screen phone_settings_app():
    vbox:
        xfill True
        yfill True
        spacing 10
        text "ÁUDIO" size 11 color "#b5f2e8" bold True
        text "Volume geral" size 9 color "#ffffff"
        bar value Preference("main volume") xfill True id "phone_setting_main_volume"
        text "Música" size 9 color "#ffffff"
        bar value Preference("music volume") xfill True
        text "Efeitos sonoros" size 9 color "#ffffff"
        bar value Preference("sound volume") xfill True
        text "LEITURA" size 11 color "#b5f2e8" bold True
        text "Velocidade do texto" size 9 color "#ffffff"
        bar value Preference("text speed") xfill True
        textbutton ("Avanço automático: ligado" if _preferences.afm_enable else "Avanço automático: desligado") action Preference("auto-forward", "toggle") style "phone_track_button"
        text "TELA" size 11 color "#b5f2e8" bold True
        hbox:
            spacing 6
            textbutton "Janela" action Preference("display", "window") style "phone_track_button"
            textbutton "Tela cheia" action Preference("display", "fullscreen") style "phone_track_button"
        textbutton ("Reduzir animações: ligado" if persistent.reduce_motion else "Reduzir animações: desligado") action ToggleField(persistent, "reduce_motion") style "phone_track_button"

screen messaging_delivery_clock():
    $ active_pending_session = next((key for key, value in messaging_pending_delivery.items() if messaging_is_open(value.get("conversation"))), None)
    if not messaging_delivery_paused and active_pending_session is not None:
        timer 0.1 action Function(messaging_tick_pending, active_pending_session) repeat True modal False id "messaging_delivery_clock"

screen simple_game():
    vbox:
        xfill True
        yfill True
        spacing 16
        text "COUNT // JOGUINHO" size 14 color "#b5f2e8" bold True
        text "Toque no alvo dez vezes." size 11 color "#aab7c8"
        frame:
            xfill True
            yfill True
            background Solid("#101a29")
            vbox:
                xalign 0.5 yalign 0.5 spacing 15
                text ("VOCÃŠ CONSEGUIU!" if minigame_clicks >= 10 else "TOQUES: [minigame_clicks] / 10") size 12 color "#a5e9df" bold True xalign 0.5
                button:
                    xysize (130, 70)
                    background Solid("#247965")
                    hover_background Solid("#35a58b")
                    action SetVariable("minigame_clicks", min(10, minigame_clicks + 1))
                    text ("VITÃ“RIA âœ“" if minigame_clicks >= 10 else "TOQUE!") size 14 color "#ffffff" bold True xalign 0.5 yalign 0.5
                textbutton "REINICIAR" action SetVariable("minigame_clicks", 0) style "inline_action_button" xalign 0.5

screen messaging_app(view_w, view_h):
    $ messaging_initialize()
    if not messaging_tutorial_done:
        $ messaging_begin_tutorial()
    $ c = MSG_UI_CONFIG["colors"]
    $ pad = msg_px(view_w, "page_pad")
    $ phone_page = phone_nav[-1] if phone_nav else "home"
    if phone_page == "messages":
        vbox:
            xfill True
            yfill True
            spacing 0
            fixed:
                xfill True
                ysize msg_px(view_h, "header_height")
                textbutton "<" action [Function(phone_click_sound), Function(phone_back)] id "phone_back":
                    xpos 0
                    xsize msg_px(view_w, "header_button")
                    yfill True
                    padding (0, 0)
                    background None
                    hover_background None
                    text_font MSG_UI_CONFIG["font"]
                    text_size msg_font(view_w, "title")
                    text_color c["primary"]
                    text_hover_color c["primary"]
                text "Mensagens" xpos msg_px(view_w, "header_button") + msg_px(view_w, "chat_gap") xanchor 0.0 yalign 0.5 size msg_font(view_w, "title") font MSG_UI_CONFIG["font"] color c["primary"] bold True
            frame:
                xfill True
                ysize msg_px(view_h, "search_height")
                padding (pad, 0, pad, 0)
                background Frame(MSG_UI_CONFIG["assets"]["surface"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
                fixed:
                    xfill True
                    yfill True
                    $ search_icon_size = msg_px(view_w, "search_icon")
                    $ search_gap = msg_px(view_w, "chat_gap")
                    add MSG_UI_CONFIG["assets"]["search_icon"] xpos 0 yalign 0.5 xysize (search_icon_size, search_icon_size)
                    text MSG_UI_CONFIG["search_text"] xpos search_icon_size + search_gap xanchor 0.0 yalign 0.5 size msg_font(view_w, "search") font MSG_UI_CONFIG["font"] color c["secondary"] layout "nobreak"
            null height msg_px(view_h, "bubble_gap_change")
            viewport:
                id "messaging_list_view"
                xfill True
                yfill True
                mousewheel True
                draggable True
                vbox:
                    xfill True
                    for conv in messaging_sorted_conversations():
                        if conv in PHONE_CONTACT_INFO:
                            use msg_conversation_row(conv, view_w, view_h)
    elif phone_page == "group_details":
        use msg_group_details(view_w, view_h)
    else:
        $ conv = phone_chat_atual or messaging_selected_conversation
        $ info = PHONE_CONTACT_INFO.get(conv, {"name": conv})
        $ history = messaging_history.get(conv, [])
        $ conversation_session = messaging_session_for_conversation(conv)
        $ pending_delivery = messaging_pending_delivery.get(conversation_session) if conversation_session else None
        $ pending_message = pending_delivery.get("current") if pending_delivery else None
        $ current = messaging_current_round(conversation_session) if conversation_session else None
        $ chat_header_height = msg_px(view_h, "chat_header")
        $ back_width = msg_px(view_w, "header_button")
        $ header_avatar_d = msg_px(view_w, "chat_avatar")
        $ header_gap = msg_px(view_w, "chat_gap")
        $ header_avatar_path = MSG_UI_CONFIG["avatars"].get(conv, MSG_UI_CONFIG["fallback_avatars"].get(conv))
        $ chat_divider_height = max(1, msg_px(view_w, "divider"))
        $ reply_height = msg_px(view_h, "reply_panel") if current and not messaging_pending_delivery else msg_px(view_h, "composer_panel")
        $ history_height = max(1, view_h - chat_header_height - chat_divider_height - reply_height)
        vbox:
            xfill True
            yfill True
            spacing 0
            fixed:
                xfill True
                ysize chat_header_height
                frame:
                    xpos 0
                    xsize back_width
                    yfill True
                    padding (0, 0)
                    background None
                    textbutton "<" action [Function(phone_click_sound), Function(phone_back)] id "phone_back":
                        xfill True
                        yfill True
                        padding (0, 0)
                        background None
                        hover_background None
                        text_font MSG_UI_CONFIG["font"]
                        text_size msg_font(view_w, "title")
                        text_color c["primary"]
                        text_hover_color c["primary"]
                if conv == "group":
                    button:
                        id "msg_group_details"
                        xpos back_width
                        xsize view_w - back_width
                        yfill True
                        padding (0, 0)
                        background None
                        hover_background None
                        action Function(phone_open, "group_details")
                if header_avatar_path:
                    add header_avatar_path xpos back_width + header_gap yalign 0.5 xysize (header_avatar_d, header_avatar_d) fit "cover"
                vbox:
                    xpos back_width + header_gap + header_avatar_d + header_gap
                    yalign 0.5
                    xsize view_w - (back_width + header_gap + header_avatar_d + 2 * header_gap)
                    spacing 0
                    text info["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True xalign 0.0
                    text (MSG_UI_CONFIG["group_subtitle"] if conv == "group" else MSG_UI_CONFIG["private_subtitle"]) size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"] xalign 0.0
            add Solid(c["divider"]) xysize (view_w, chat_divider_height)
            viewport:
                id "messaging_history_view"
                xfill True
                ysize history_height
                mousewheel True
                draggable True
                yinitial 1.0
                fixed:
                    xfill True
                    yminimum history_height
                    vbox:
                        xfill True
                        yalign 1.0
                        for i, item in enumerate(history):
                            $ starts_group = i == 0 or history[i - 1]["own"] or history[i - 1]["sender"] != item["sender"]
                            $ ends_group = i == len(history) - 1 or history[i + 1]["own"] or history[i + 1]["sender"] != item["sender"]
                            if i == 0 or item.get("day", story_day) != history[i - 1].get("day", story_day):
                                frame:
                                    xalign 0.5
                                    padding (msg_px(view_w, "page_pad"), 2)
                                    background Frame(MSG_UI_CONFIG["assets"]["surface"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                                    text ("Hoje" if item.get("day", story_day) == story_day else item.get("day", "Hoje").capitalize()) size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                            if i > 0:
                                null height msg_px(view_h, "bubble_gap_same" if not starts_group else "bubble_gap_change")
                            use msg_chat_bubble(item["sender"], item["text"], item["time"], item["own"], conv, starts_group, ends_group, view_w, view_h)
            frame:
                xfill True
                ysize reply_height
                padding (pad, msg_px(view_h, "bubble_gap"), pad, msg_px(view_h, "bubble_gap"))
                background Solid(c["surface"])
                if current and not messaging_pending_delivery:
                    vbox:
                        xfill True
                        yfill True
                        spacing msg_px(view_h, "bubble_gap")
                        text MSG_UI_CONFIG["reply_title"] size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                        for i, option in enumerate(current["choices"][:3]):
                            button:
                                id ("message_choice_" + str(i))
                                xfill True
                                yfill True
                                ysize msg_px(view_h, "reply_button")
                                padding (pad, 4)
                                background Frame(MSG_UI_CONFIG["assets"]["received"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                                hover_background Frame(MSG_UI_CONFIG["assets"]["sent"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                                action Function(messaging_submit_choice, i, conversation_session)
                                text option[0] size msg_font(view_w, "choice") font MSG_UI_CONFIG["font"] color c["primary"] hover_color c["primary"] xalign 0.5 yalign 0.5 text_align 0.5
                else:
                    vbox:
                        xfill True
                        yfill True
                        spacing msg_px(view_h, "bubble_gap")
                        if pending_message and pending_delivery["conversation"] == conv:
                            use msg_typing_indicator(pending_message["sender"], view_w, view_h)
                        frame:
                            xfill True
                            ysize max(msg_px(view_h, "composer_panel") - 2 * msg_px(view_h, "bubble_gap"), msg_font(view_w, "body") * 2)
                            padding (msg_px(view_w, "bubble_pad_x"), 0)
                            background Frame(Solid(MSG_UI_CONFIG["colors"]["received"]), MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                            hbox:
                                xfill True
                                yfill True
                                text "Mensagem..." size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["secondary"] yalign 0.5
                                null xfill True
                                text "↑" size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["secondary"] xalign 1.0 yalign 0.5
            if conv in ("blonde", "gothic", "popular") and conv not in messaging_contacts:
                textbutton "Adicionar contato" action Function(messaging_add_contact, conv) style "msg_header_button" xfill True id "msg_add_open_contact"

screen msg_typing_indicator(sender, view_w, view_h):
    default typing_phase = 0
    $ sender_id = msg_contact_id_for_sender(sender)
    $ c = MSG_UI_CONFIG["colors"]
    $ sender_color = c["nanami"] if sender_id == "blonde" else c["akari"] if sender_id == "popular" else c["rei"] if sender_id == "gothic" else c["secondary"]
    $ typing_dots = "..." if persistent.reduce_motion else (".  " if typing_phase == 0 else ".. " if typing_phase == 1 else "...")
    if not persistent.reduce_motion:
        timer 0.27 repeat True action SetScreenVariable("typing_phase", (typing_phase + 1) % 3) modal False
    hbox:
        xfill True
        spacing msg_px(view_w, "page_pad") // 2
        null width msg_px(view_w, "chat_margin") + msg_px(view_w, "chat_avatar") + msg_px(view_w, "page_pad") // 2
        text "[sender] está digitando[typing_dots]" size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color sender_color

screen msg_conversation_row(contact, view_w, view_h):
    $ c = MSG_UI_CONFIG["colors"]
    $ info = PHONE_CONTACT_INFO[contact]
    $ history = messaging_history.get(contact, [])
    $ preview = messaging_preview(contact)
    $ last_time = history[-1]["time"] if history else ""
    $ d = msg_px(view_w, "avatar")
    $ meta_width = msg_px(view_w, "row_meta")
    $ column_gap = msg_px(view_w, "chat_gap")
    button:
        id ("messaging_open_" + contact)
        xfill True
        ysize msg_px(view_h, "row_height")
        padding (msg_px(view_w, "page_pad"), 0)
        background None
        hover_background Solid(c["surface_hover"])
        action Function(phone_open_chat, contact)
        hbox:
            xfill True
            yfill True
            xsize view_w - 2 * msg_px(view_w, "page_pad")
            spacing column_gap
            use msg_avatar(contact, d)
            vbox:
                xsize view_w - 2 * msg_px(view_w, "page_pad") - d - meta_width - 2 * column_gap
                yalign 0.5
                spacing 2
                text info["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True xfill True layout "nobreak"
                text preview size msg_font(view_w, "preview") font MSG_UI_CONFIG["font"] color c["secondary"] xmaximum int(view_w - 2 * msg_px(view_w, "page_pad") - d - meta_width - 2 * column_gap) layout "nobreak"
            vbox:
                xsize meta_width
                yalign 0.5
                spacing 4
                text last_time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color c["secondary"] xfill True text_align 1.0
                if messaging_unread.get(contact, 0) > 0:
                    fixed:
                        xysize (msg_px(view_w, "chat_avatar") // 2, msg_px(view_w, "chat_avatar") // 2)
                        xalign 1.0
                        add MSG_UI_CONFIG["assets"]["badge"] xysize (msg_px(view_w, "chat_avatar") // 2, msg_px(view_w, "chat_avatar") // 2)
                        text "[messaging_unread[contact]]" size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["primary"] xalign 0.5 yalign 0.5
    $ divider_x = msg_px(view_w, "page_pad") + d + column_gap
    add Solid(c["divider"]) xpos divider_x xysize (max(1, view_w - divider_x - msg_px(view_w, "page_pad")), max(1, msg_px(view_h, "divider")))

screen msg_avatar(contact, diameter):
    $ avatar_path = MSG_UI_CONFIG["avatars"].get(contact)
    $ fallback_path = MSG_UI_CONFIG["fallback_avatars"].get(contact)
    if avatar_path:
        add avatar_path xysize (diameter, diameter) fit "cover"
    elif fallback_path:
        add fallback_path xysize (diameter, diameter) fit "cover"
    else:
        text PHONE_CONTACT_INFO.get(contact, {}).get("name", " ")[0].upper() size int(diameter * 0.48) color MSG_UI_CONFIG["colors"]["primary"] xalign 0.5 yalign 0.5

screen msg_chat_bubble(sender, message, time, own, conversation, show_name, show_avatar, view_w, view_h):
    $ c = MSG_UI_CONFIG["colors"]
    $ sender_id = msg_contact_id_for_sender(sender) or "friend"
    $ sender_color = c["nanami"] if sender_id == "blonde" else c["akari"] if sender_id == "popular" else c["rei"] if sender_id == "gothic" else c["secondary"]
    $ max_width = int(view_w * MSG_UI_CONFIG["ratio"]["bubble_width"])
    $ avatar_d = msg_px(view_w, "chat_avatar")
    hbox:
        xfill True
        spacing msg_px(view_w, "page_pad") // 2
        if own:
            null width 0 xfill True
            frame:
                xmaximum max_width
                background Frame(MSG_UI_CONFIG["assets"]["sent"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
                padding (msg_px(view_w, "bubble_pad_x"), msg_px(view_h, "bubble_pad_y"))
                vbox:
                    spacing 2
                    text msg_display_text(sender, message, own) size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["primary"] xmaximum int(max_width - 2 * msg_px(view_w, "bubble_pad_x"))
                    text time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color "#D9E2FF" xalign 1.0
        else:
            null width msg_px(view_w, "chat_margin")
            if show_avatar:
                fixed:
                    xysize (avatar_d, avatar_d)
                    yalign 1.0
                    use msg_avatar(sender_id, avatar_d)
            else:
                null width avatar_d
            vbox:
                xmaximum max_width
                spacing 1
                if conversation == "group" and show_name:
                    text sender size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color sender_color bold True
                frame:
                    xmaximum max_width
                    background Frame(MSG_UI_CONFIG["assets"]["received"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
                    padding (msg_px(view_w, "bubble_pad_x"), msg_px(view_h, "bubble_pad_y"))
                    vbox:
                        spacing 2
                        text msg_display_text(sender, message, own) size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["primary"] xmaximum int(max_width - 2 * msg_px(view_w, "bubble_pad_x"))
                        text time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color c["secondary"] xalign 1.0
            null width 0 xfill True

screen msg_group_details(view_w, view_h):
    $ c = MSG_UI_CONFIG["colors"]
    vbox:
        xfill True
        yfill True
        spacing 0
        hbox:
            xfill True
            ysize msg_px(view_h, "header_height")
            frame:
                xsize msg_px(view_w, "header_button")
                yfill True
                padding (0, 0)
                background None
                textbutton "<" action [Function(phone_click_sound), Function(phone_back)] id "phone_back":
                    xfill True
                    yfill True
                    padding (0, 0)
                    background None
                    hover_background None
                    text_font MSG_UI_CONFIG["font"]
                    text_size msg_font(view_w, "title")
                    text_color c["primary"]
                    text_hover_color c["primary"]
            text "Integrantes" size msg_font(view_w, "title") font MSG_UI_CONFIG["font"] color c["primary"] bold True yalign 0.5
        add Solid(c["divider"]) xysize (view_w, max(1, msg_px(view_w, "divider")))
        viewport:
            xfill True
            yfill True
            mousewheel True
            vbox:
                xfill True
                spacing msg_px(view_h, "bubble_gap")
                for contact in ("popular", "blonde", "gothic"):
                    hbox:
                        xfill True
                        spacing msg_px(view_w, "page_pad")
                        use msg_avatar(contact, msg_px(view_w, "chat_avatar"))
                        vbox:
                            yalign 0.5
                            text PHONE_CONTACT_INFO[contact]["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True
                            text PHONE_CONTACT_INFO[contact]["number"] size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                        if contact not in messaging_contacts:
                            textbutton "Adicionar" action Function(messaging_add_contact, contact) style "msg_header_button" yalign 0.5 id ("msg_add_" + contact)
                hbox:
                    spacing msg_px(view_w, "page_pad")
                    use msg_avatar("group", msg_px(view_w, "chat_avatar"))
                    vbox:
                        yalign 0.5
                        text protagonist_name size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True
                        text "090-0000-0317" size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]

screen gallery_app():
    vbox:
        spacing 6
        text "4 imagens compartilhadas" size 9 color "#9cacbf"
        if gallery_selection is not None:
            $ item = GALLERY_ITEMS[gallery_selection]
            frame:
                xfill True ysize 220
                background Solid(item[2])
                padding (8, 8)
                vbox:
                    yalign 0.5 spacing 6
                    text "â–§" size 36 color "#ffffffaa" xalign 0.5
                    text item[0] size 12 color "#ffffff" xalign 0.5 bold True
                    text item[1] size 9 color "#f7edf0" xalign 0.5 text_align 0.5
        else:
            grid 2 2:
                spacing 5
                for i, item in enumerate(GALLERY_ITEMS):
                    button:
                        xfill True ysize 84
                        background Solid(item[2])
                        hover_background Solid("#a1aaa9")
                        action [SetVariable("gallery_selection", i), Function(phone_open, "gallery_detail")]
                        vbox:
                            xalign 0.5 yalign 0.5 spacing 3
                            text "â–§" size 18 color "#ffffffcc" xalign 0.5
                            text item[0] size 8 color "#ffffff" xalign 0.5 bold True
                            text "ABRIR â€º" size 7 color "#f1e8e8" xalign 0.5

screen music_app():
    vbox:
        spacing 7
        text "Biblioteca Â· demonstraÃ§Ã£o" size 9 color "#9cacbf"
        frame:
            xfill True ysize 105
            background Solid("#293654")
            vbox:
                xalign 0.5 yalign 0.5 spacing 2
                text "â™«" size 24 color "#c4b5fd" xalign 0.5
                text "[selected_track]" size 11 color "#ffffff" xalign 0.5 bold True
                text "00:42 / --:--" size 8 color "#c6cad8" xalign 0.5
        text "TOCADAS RECENTEMENTE" size 8 color "#8ad8d0" bold True
        for title, detail in PHONE_TRACKS:
            textbutton "â™«  [title]" action SetVariable("selected_track", title) style "phone_track_button"

init python:
    def phone_click_sound():
        renpy.sound.play("audio/phone_tap.wav", channel="sound")

    def _phone_reply(kind, message=None):
        global unread_messages
        unread_messages = 0

