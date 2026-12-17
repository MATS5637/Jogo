default phone_nav = ["home"]
default phone_chat_atual = None

init python:
    phone_menu_open = False

    def phone_launch():
        global phone_nav, phone_app, phone_chat_atual, phone_opened, messaging_selected_conversation
        phone_nav = ["home"]
        phone_app = "home"
        phone_chat_atual = None
        phone_opened = True
        messaging_selected_conversation = "list"

    def phone_open(tela):
        global phone_nav, phone_app, messaging_selected_conversation, unread_messages
        if not phone_nav:
            phone_nav = ["home"]
        if phone_nav[-1] == tela:
            return
        phone_nav = list(phone_nav) + [tela]
        if tela == "home":
            phone_nav = ["home"]
            phone_app = "home"
        elif tela == "messages":
            phone_app = "MSG"
            messaging_selected_conversation = "list"
            unread_messages = 0
        elif tela == "chat":
            phone_app = "MSG"
            messaging_selected_conversation = phone_chat_atual
        elif tela == "group_details":
            phone_app = "MSG"
            messaging_selected_conversation = "group_details"
        elif tela == "gallery_detail":
            phone_app = "Galeria"
        else:
            phone_app = tela

    def phone_open_chat(conversation):
        global phone_chat_atual
        phone_chat_atual = conversation
        messaging_select_conversation(conversation)
        phone_open("chat")

    def phone_back():
        global phone_nav, phone_app, messaging_selected_conversation
        if len(phone_nav) <= 1:
            return
        phone_nav = list(phone_nav[:-1])
        page = phone_nav[-1]
        if page == "home":
            phone_app = "home"
        elif page == "messages":
            phone_app = "MSG"
            messaging_selected_conversation = "list"
        elif page == "chat":
            phone_app = "MSG"
            messaging_selected_conversation = phone_chat_atual
        elif page == "group_details":
            phone_app = "MSG"
            messaging_selected_conversation = "group_details"
        else:
            phone_app = page

    def phone_close():
        global phone_nav, phone_app, phone_opened, messaging_selected_conversation
        phone_nav = ["home"]
        phone_app = "home"
        phone_opened = False
        messaging_selected_conversation = "list"

    def phone_restore_after_load():
        global phone_menu_open
        phone_menu_open = False
        if phone_opened:
            renpy.show_screen("phone")

    config.after_load_callbacks.append(phone_restore_after_load)

label phone_save_flow:
    $ phone_menu_open = True
    call screen save
    $ phone_menu_open = False
    return

label phone_load_flow:
    $ phone_menu_open = True
    call screen load
    $ phone_menu_open = False
    return

label phone_overlay_flow:
    call screen phone
    return
