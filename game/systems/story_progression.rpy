## Controle compartilhado por cenas e sistemas. Atos B–D seguem intencionalmente abertos.
default current_act = "A"
default story_day = "sexta-feira"
default story_checkpoint = "inicio"
default route_choice = None
default affection_blonde = 0
default affection_popular = 0
default affection_gothic = 0
default protagonist_tone = 0
default unlocked_apps = ["MSG", "Galeria", "Músicas"]
default unread_messages = 0
default phone_opened = False
default phone_available = False
default phone_used_today = False
default phone_app = "home"
default gallery_selection = None
default phone_tab = "group"
default minigame_clicks = 0
default route_encountered = False
default ending_demo_seen = False

init python:
    ACT_ORDER = ("A", "B", "C", "D")

    def story_variant(base_value, act_variants=None, route_variants=None):
        """Choose an internal game asset/text variant from act and route state."""
        act_variants = act_variants or {}
        route_variants = route_variants or {}
        result = base_value
        if current_act in ACT_ORDER:
            for act in ACT_ORDER[:ACT_ORDER.index(current_act) + 1]:
                result = act_variants.get(act, result)
        return route_variants.get(route_choice, result)

    def add_affection(route, amount=1):
        """Incremento centralizado para facilitar escolhas e condições futuras."""
        global affection_blonde, affection_popular, affection_gothic
        if route == "blonde": affection_blonde += amount
        elif route == "popular": affection_popular += amount
        elif route == "gothic": affection_gothic += amount

    def set_main_route(route):
        global route_choice, route_encountered
        route_choice = route
        route_encountered = True

