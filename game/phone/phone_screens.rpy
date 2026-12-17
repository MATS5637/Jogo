screen phone_shortcut():
    if phone_opened and not renpy.get_screen("save") and not renpy.get_screen("load"):
        key "K_ESCAPE" action (Function(phone_back) if len(phone_nav) > 1 else [Function(phone_close), Hide("phone"), Return()])
    if (phone_available and not phone_used_today) or messaging_active_session is not None:
        key "K_TAB" action [SetVariable("phone_used_today", True), SetVariable("phone_available", False), Function(phone_launch), Call("phone_overlay_flow")]

screen quick_menu():
    if not main_menu and not renpy.get_screen("phone"):
        hbox:
            xalign 0.985
            yalign 0.985
            spacing 8
            if (phone_available and not phone_used_today) or messaging_active_session is not None:
                textbutton "CELULAR  [unread_messages]" action [SetVariable("phone_used_today", True), SetVariable("phone_available", False), Function(phone_launch), Call("phone_overlay_flow")] style "small_utility_button"
            textbutton "SALVAR" action ShowMenu("save") style "small_utility_button"

transform phone_scene_motion:
    on show:
        alpha 0.0
        zoom 1.035
        ease 0.4 alpha 1.0 zoom 1.0
    yoffset 0
    linear 0.9 yoffset 1
    linear 0.9 yoffset 0
    repeat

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
        at phone_scene_motion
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
                add Solid(colors["ink"])
                if phone_page in ("messages", "chat", "group_details"):
                    vbox:
                        xfill True
                        yfill True
                        null height msg_px(ph, "top_inset")
                        if phone_page == "messages":
                            hbox:
                                xfill True
                                ysize msg_px(ph, "header_height")
                                text "Mensagens" size msg_font(pw, "title") font MSG_UI_CONFIG["font"] color MSG_UI_CONFIG["colors"]["primary"] bold True yalign 0.5
                        frame:
                            xfill True
                            yfill True
                            padding (msg_px(pw, "page_pad"), msg_px(ph, "bubble_pad_y"))
                            background Solid(MSG_UI_CONFIG["colors"]["background"])
                            use messaging_app(pw, ph)
                else:
                    vbox:
                        xfill True yfill True
                        null height int(ph * 0.145)
                        hbox:
                            xfill True
                            text ("GALERIA" if phone_app == "Galeria" else ("M\u00daSICA" if phone_app == "M\u00fasicas" else PHONE_VISUAL["texts"]["game_name"])) size 12 color colors["text"] bold True xalign 0.5 yalign 0.5
                        frame:
                            xfill True yfill True
                            background Solid("#101321ee")
                            padding (8, 6)
                            if phone_app == "Galeria":
                                use gallery_app
                            elif phone_app == "M\u00fasicas":
                                use music_app
                            elif phone_app == "Jogo":
                                use simple_game

        add PHONE_VISUAL["frame"] xysize (sw, sh)
        add "images/phone/phone_hand_glow.png" xysize (sw, sh)
        if len(phone_nav) > 1:
            textbutton "<" action [Function(phone_click_sound), Function(phone_back)] style "phone_close_button" id "phone_back":
                xpos px + int(pw * 0.035)
                ypos py + int(ph * 0.065)
        hbox:
            xpos px + int(pw * (0.15 if len(phone_nav) > 1 else 0.04))
            ypos py + int(ph * 0.068)
            xsize int(pw * (0.80 if len(phone_nav) > 1 else 0.92))
            text ("21:08" if messaging_active_session in ("friday_night", "saturday_night", "tuesday_night", "thursday_night", "next_friday_night", "next_saturday_night") else "09:17") size max(11, int(pw * 0.036)) font MSG_UI_CONFIG["font"] color "#fff8ff" bold True
            null width 0 xfill True
            text "4G  WIFI  100%" size max(10, int(pw * 0.033)) font MSG_UI_CONFIG["font"] color "#fff8ff" bold True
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

screen phone_home(view_w, view_h):
    $ colors = PHONE_VISUAL["colors"]
    vbox:
        xfill True yfill True
        null height msg_px(view_h, "top_inset")
        grid 4 3:
            xfill True
            xspacing int(view_w * 0.012)
            yspacing int(view_h * 0.012)
            for title, icon in PHONE_VISUAL["decorative_apps"]:
                use decorative_tile(title, icon, view_w, view_h)
        null yfill True
        hbox:
            xfill True
            ysize int(view_h * 0.12)
            spacing int(view_w * 0.012)
            for title, icon, app in PHONE_VISUAL["dock"]:
                use app_tile(title, icon, app, view_w, view_h)
        null height int(view_h * 0.025)

screen app_tile(title, icon, app, view_w, view_h):
    $ icon_path = "images/phone/" + icon
    button:
        id ("phone_msg" if app == "MSG" else ("phone_gallery" if app == "Galeria" else ("phone_music" if app == "M\u00fasicas" else "phone_game")))
        xsize int(view_w * 0.235)
        ysize int(view_h * 0.12)
        background None
        hover_background None
        action [Function(phone_click_sound), Function(phone_open, "messages" if app == "MSG" else app)]
        vbox:
            xalign 0.5 yalign 0.5 spacing 2
            fixed:
                xysize (int(view_w * 0.13), int(view_h * 0.065))
                add icon_path xysize (int(view_w * 0.13), int(view_h * 0.065)) at phone_icon_hover
                if app == "MSG" and unread_messages > 0:
                    frame:
                        xalign 1.0 yalign 0.0
                        background Solid("#d94d75")
                        padding (3, 1)
                        text "[unread_messages]" size 8 color "#ffffff" bold True
            text title size 8 color "#ffffff" xalign 0.5 outlines [(1, "#090813bb", 0, 0)]

screen decorative_tile(title, icon, view_w, view_h):
    $ icon_path = "images/phone/" + icon
    button:
        xfill True
        ysize int(view_h * 0.085)
        background None
        hover_background None
        action [Function(phone_click_sound), Show("phone_notice", message=PHONE_VISUAL["texts"]["decorative_notice"])]
        vbox:
            xalign 0.5 spacing 2
            add icon_path xysize (int(view_w * 0.115), int(view_h * 0.058)) at phone_icon_hover
            text title size 7 color "#fffaff" xalign 0.5 outlines [(1, "#090813dd", 0, 0)]

screen phone_notice(message):
    zorder 300
    timer 1.5 action Hide("phone_notice")
    $ rx, ry, rw, rh = PHONE_VISUAL["screen_rect"]
    $ px, py = int(config.screen_width * rx), int(config.screen_height * ry)
    $ pw, ph = int(config.screen_width * rw), int(config.screen_height * rh)
    frame:
        xpos px + int(pw * 0.1)
        ypos py + int(ph * 0.62)
        xsize int(pw * 0.8)
        background Solid("#171321ee")
        padding (8, 7)
        text message size 10 color "#f8f1ff" xalign 0.5 text_align 0.5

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
            spacing msg_px(view_h, "bubble_gap")
            frame:
                xfill True
                ysize msg_px(view_h, "search_height")
                padding (pad, 0)
                background Frame(MSG_UI_CONFIG["assets"]["surface"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
                hbox:
                    spacing pad
                    add MSG_UI_CONFIG["assets"]["search_icon"] xysize (msg_px(view_w, "chat_avatar"), msg_px(view_w, "chat_avatar")) yalign 0.5
                    text MSG_UI_CONFIG["search_text"] size msg_font(view_w, "search") font MSG_UI_CONFIG["font"] color c["secondary"] yalign 0.5
            viewport:
                id "messaging_list_view"
                xfill True
                yfill True
                mousewheel True
                draggable True
                vbox:
                    xfill True
                    for conv in messaging_contacts + [key for key in messaging_history if key not in messaging_contacts]:
                        if conv in PHONE_CONTACT_INFO:
                            use msg_conversation_row(conv, view_w, view_h)
    elif phone_page == "group_details":
        use msg_group_details(view_w, view_h)
    else:
        $ conv = phone_chat_atual or messaging_selected_conversation
        $ info = PHONE_CONTACT_INFO.get(conv, {"name": conv})
        $ history = messaging_history.get(conv, [])
        vbox:
            xfill True
            yfill True
            spacing msg_px(view_h, "bubble_gap")
            hbox:
                xfill True
                ysize msg_px(view_h, "chat_header")
                null width msg_px(view_w, "chat_margin")
                if conv == "group":
                    button:
                        id "msg_group_details"
                        background None
                        hover_background None
                        action Function(phone_open, "group_details")
                        hbox:
                            spacing msg_px(view_w, "chat_gap")
                            use msg_avatar(conv, msg_px(view_w, "chat_avatar"))
                            vbox:
                                yalign 0.5
                                text info["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True
                                text MSG_UI_CONFIG["group_subtitle"] size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                else:
                    hbox:
                        spacing msg_px(view_w, "chat_gap")
                        use msg_avatar(conv, msg_px(view_w, "chat_avatar"))
                        vbox:
                            yalign 0.5
                            text info["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True
                            text MSG_UI_CONFIG["private_subtitle"] size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                null width msg_px(view_w, "chat_margin")
            add Solid(c["divider"]) xysize (view_w, max(1, msg_px(view_w, "divider")))
            viewport:
                id "messaging_history_view"
                xfill True
                yfill True
                ysize msg_px(view_h, "history_height")
                mousewheel True
                draggable True
                yinitial 1.0
                vbox:
                    xfill True
                    spacing msg_px(view_h, "bubble_gap")
                    for i, item in enumerate(history):
                        $ show_avatar = (i == 0 or history[i - 1]["own"] or history[i - 1]["sender"] != item["sender"])
                        use msg_chat_bubble(item["sender"], item["text"], item["time"], item["own"], conv, show_avatar, view_w, view_h)
                    null height msg_px(view_h, "history_bottom_pad")
            if messaging_active_session and messaging_conversation_for_session(messaging_active_session) == conv:
                $ current = messaging_current_round()
                if current:
                    frame:
                        xfill True
                        ysize msg_px(view_h, "reply_panel")
                        padding (pad, msg_px(view_h, "bubble_gap"))
                        background Solid(c["surface"])
                        vbox:
                            xfill True
                            spacing msg_px(view_h, "bubble_gap")
                            text MSG_UI_CONFIG["reply_title"] size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["secondary"]
                            for i, option in enumerate(current["choices"][:3]):
                                button:
                                    id ("message_choice_" + str(i))
                                    xfill True
                                    ysize msg_px(view_h, "reply_button")
                                    padding (8, 4)
                                    background Frame(MSG_UI_CONFIG["assets"]["received"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                                    hover_background Frame(MSG_UI_CONFIG["assets"]["sent"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"], MSG_UI_CONFIG["fixed_sizes"]["button_radius"])
                                    action Function(messaging_submit_choice, i)
                                    text option[0] size msg_font(view_w, "choice") font MSG_UI_CONFIG["font"] color c["primary"] hover_color c["primary"] xalign 0.5 yalign 0.5 text_align 0.5
            elif conv not in messaging_contacts:
                textbutton "Adicionar contato" action Function(messaging_add_contact, conv) style "msg_header_button" xfill True

screen msg_conversation_row(contact, view_w, view_h):
    $ c = MSG_UI_CONFIG["colors"]
    $ history = messaging_history.get(contact, [])
    $ info = PHONE_CONTACT_INFO[contact]
    $ preview = history[-1]["text"] if history else "Nova conversa"
    $ preview = preview[:24] + ("..." if len(preview) > 24 else "")
    $ last_time = history[-1]["time"] if history else ""
    $ d = msg_px(view_w, "avatar")
    button:
        id ("messaging_open_" + contact)
        xfill True
        ysize msg_px(view_h, "row_height")
        padding (msg_px(view_w, "page_pad"), 2)
        background None
        hover_background Solid(c["surface_hover"])
        action Function(phone_open_chat, contact)
        hbox:
            xfill True
            yfill True
            spacing msg_px(view_w, "page_pad")
            use msg_avatar(contact, d)
            vbox:
                xsize int(view_w * 0.48)
                yalign 0.5
                spacing 2
                text info["name"] size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color c["primary"] bold True
                text preview size msg_font(view_w, "preview") font MSG_UI_CONFIG["font"] color c["secondary"] layout "nobreak"
            vbox:
                xsize msg_px(view_w, "avatar")
                yalign 0.5
                xalign 1.0
                spacing 4
                text last_time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color c["secondary"] xalign 1.0
                if messaging_unread.get(contact, 0) > 0:
                    fixed:
                        xysize (msg_px(view_w, "chat_avatar") // 2, msg_px(view_w, "chat_avatar") // 2)
                        xalign 1.0
                        add MSG_UI_CONFIG["assets"]["badge"] xysize (msg_px(view_w, "chat_avatar") // 2, msg_px(view_w, "chat_avatar") // 2)
                        text "[messaging_unread[contact]]" size msg_font(view_w, "small") font MSG_UI_CONFIG["font"] color c["primary"] xalign 0.5 yalign 0.5
    add Solid(c["divider"]) xysize (view_w, max(1, msg_px(view_h, "bubble_gap") // 3))

screen msg_avatar(contact, diameter):
    $ avatar_path = MSG_UI_CONFIG["avatars"].get(contact)
    $ fallback_path = MSG_UI_CONFIG["fallback_avatars"].get(contact)
    if avatar_path:
        add avatar_path xysize (diameter, diameter)
    elif fallback_path:
        add fallback_path xysize (diameter, diameter)
    else:
        text PHONE_CONTACT_INFO.get(contact, {}).get("name", " ")[0].upper() size int(diameter * 0.48) color MSG_UI_CONFIG["colors"]["primary"] xalign 0.5 yalign 0.5

screen msg_chat_bubble(sender, message, time, own, conversation, show_avatar, view_w, view_h):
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
                    xfill True
                    spacing 2
                    text msg_clean_text(sender, message) size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["primary"] xmaximum int(max_width - 2 * msg_px(view_w, "bubble_pad_x"))
                    text time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color "#D9E2FF" xalign 1.0
        else:
            null width msg_px(view_w, "chat_margin")
            if show_avatar:
                use msg_avatar(sender_id, avatar_d)
            else:
                null width avatar_d
            vbox:
                xmaximum max_width
                spacing 1
                if conversation == "group" and show_avatar:
                    text sender size msg_font(view_w, "name") font MSG_UI_CONFIG["font"] color sender_color bold True
                frame:
                    xmaximum max_width
                    background Frame(MSG_UI_CONFIG["assets"]["received"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
                    padding (msg_px(view_w, "bubble_pad_x"), msg_px(view_h, "bubble_pad_y"))
                    vbox:
                        xfill True
                        spacing 2
                        text msg_clean_text(sender, message) size msg_font(view_w, "body") font MSG_UI_CONFIG["font"] color c["primary"] xmaximum int(max_width - 2 * msg_px(view_w, "bubble_pad_x"))
                        text time size msg_font(view_w, "time") font MSG_UI_CONFIG["font"] color c["secondary"] xalign 1.0
            null width 0 xfill True

screen msg_group_details(view_w, view_h):
    $ c = MSG_UI_CONFIG["colors"]
    vbox:
        xfill True
        yfill True
        spacing msg_px(view_h, "bubble_gap")
        hbox:
            xfill True
            ysize msg_px(view_h, "chat_header")
            text "Integrantes" size msg_font(view_w, "title") font MSG_UI_CONFIG["font"] color c["primary"] bold True yalign 0.5
        add Solid(c["divider"]) xysize (view_w, max(1, msg_px(view_w, "divider")))
        viewport:
            xfill True
            ysize int(view_h * 0.43)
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

