## Ajustes visuais exclusivos do aplicativo MSG.
define MSG_UI_CONFIG = {
    "font": "fonts/Vazirmatn-RD-UI-Light.ttf",
    "colors": {
        "background": "#0F1523",
        "surface": "#1A2234",
        "surface_hover": "#263149",
        "received": "#222B3F",
        "sent": "#3B5BDB",
        "primary": "#E8ECF4",
        "secondary": "#8A94A8",
        "divider": "#263049",
        "badge": "#3B5BDB",
        "nanami": "#C7D77E",
        "akari": "#D98B9B",
        "rei": "#B9A0EB",
        "avatar_fallback": "#46405F",
    },
    ## Fracoes relativas a altura/largura da tela interna do celular.
    "ratio": {
        "page_pad": 0.045,
        "header_button": 0.105,
        "search_icon": 0.070,
        "row_meta": 0.150,
        "screen_inset_top": 0.035,
        "screen_inset_right": 0.045,
        "screen_inset_bottom": 0.035,
        "screen_inset_left": 0.045,
        "status_height": 0.060,
        "chat_margin": 0.040,
        "chat_gap": 0.018,
        "divider": 0.003,
        "top_inset": 0.055,
        "history_bottom_pad": 0.0,
        "header_height": 0.085,
        "search_height": 0.072,
        "row_height": 0.120,
        "avatar": 0.180,
        "chat_avatar": 0.105,
        "chat_header": 0.090,
        "reply_panel": 0.270,
        "composer_panel": 0.105,
        "reply_button": 0.075,
        "bubble_width": 0.750,
        "bubble_gap": 0.008,
        "bubble_gap_same": 0.006,
        "bubble_gap_change": 0.016,
        "bubble_pad_x": 0.040,
        "bubble_pad_y": 0.013,
    },
    "font_ratio": {
        "title": 0.064,
        "name": 0.046,
        "body": 0.050,
        "preview": 0.036,
        "time": 0.037,
        "small": 0.036,
        "search": 0.043,
        "choice": 0.048,
    },
    "fixed_sizes": {
        "header_button": 14,
        "panel_radius": 28,
        "button_radius": 32,
    },
    "avatars": {
        "popular": "images/phone/avatars/akari.png",
        "blonde": "images/phone/avatars/nanami.png",
        "gothic": "images/phone/avatars/rei.png",
    },
    "fallback_avatars": {
        "group": "images/phone/ui/group.png",
        "mother": "images/phone/ui/mother.png",
        "friend": "images/phone/ui/friend.png",
    },
    "assets": {
        "search_icon": "images/phone/ui/search.png",
        "surface": "images/phone/ui/surface.png",
        "received": "images/phone/ui/received.png",
        "sent": "images/phone/ui/sent.png",
        "badge": "images/phone/ui/badge.png",
    },
    "initials": {"group": "G", "mother": "M", "friend": "A"},
    "search_text": "Buscar conversas...",
    "private_subtitle": "Conversa privada",
    "group_subtitle": "4 participantes",
    "reply_title": "Responder",
}

init python:
    def msg_px(reference, ratio_key):
        return max(1, int(reference * MSG_UI_CONFIG["ratio"][ratio_key]))

    def msg_font(reference, role):
        minimum = 11 if role in ("time", "small", "preview") else 14 if role in ("name", "choice") else 15 if role == "body" else 13
        return max(minimum, int(reference * MSG_UI_CONFIG["font_ratio"][role]))

    def msg_contact_id_for_sender(sender):
        for contact_id, info in PHONE_CONTACT_INFO.items():
            if info["name"] == sender:
                return contact_id
        return None

    def msg_clean_text(sender, message):
        prefix = str(sender) + ":"
        if message.startswith(prefix):
            return message[len(prefix):].lstrip()
        return message

    def msg_display_text(sender, message, own=False):
        message = msg_clean_text(sender, message)
        if own and " — " in message:
            return message.split(" — ", 1)[1]
        return message

style msg_header_button:
    padding (4, 2)
    background None
    hover_background Frame(MSG_UI_CONFIG["assets"]["surface"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"], MSG_UI_CONFIG["fixed_sizes"]["panel_radius"])
    color MSG_UI_CONFIG["colors"]["primary"]
    hover_color MSG_UI_CONFIG["colors"]["primary"]

style msg_header_button_text:
    font MSG_UI_CONFIG["font"]
    size MSG_UI_CONFIG["fixed_sizes"]["header_button"]
    color MSG_UI_CONFIG["colors"]["primary"]
    hover_color MSG_UI_CONFIG["colors"]["primary"]

style msg_search_text:
    font MSG_UI_CONFIG["font"]
    color MSG_UI_CONFIG["colors"]["secondary"]
