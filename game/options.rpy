## ConfiguraÃ§Ã£o central do projeto. Os nomes provisÃ³rios ficam em characters/characters.rpy.
init -100 python:
    GAME_MENU = {
        "title": "Entre Linhas",
        "tagline": "Uma hist\u00f3ria sobre o que aproxima.",
        "version": "0.1",
    }
    config.name = _(GAME_MENU["title"])
    config.version = GAME_MENU["version"]
define gui.show_name = True
define config.screen_width = 1280
define config.screen_height = 720
define config.window = "auto"
define config.window_icon = None
define config.save_directory = "EntreLinhas-1"
define config.main_menu_music = None
define config.menu_clear_layers = ["screens"]
define config.rollback_enabled = True
define config.has_autosave = True
define config.autosave_slots = 1
define config.keep_screenshot_entering_menu = True
define config.thumbnail_width = 384
define config.thumbnail_height = 216

define gui.interface_text_font = "DejaVuSans.ttf"
define gui.text_font = "DejaVuSans.ttf"
define gui.name_text_font = "DejaVuSans.ttf"
define gui.text_size = 25
define gui.name_text_size = 22
define gui.interface_text_size = 20
define gui.label_text_size = 27
define gui.title_text_size = 48
define gui.button_text_size = 21
define gui.text_color = "#f0f2f7"
define gui.interface_text_color = "#e8ecf5"
define gui.accent_color = "#8ad8d0"
define gui.idle_color = "#aab5c9"
define gui.hover_color = "#ffffff"
define gui.insensitive_color = "#667083"
define gui.muted_color = "#91a0b5"
define gui.dialogue_text_color = "#f0f2f7"
define gui.name_text_color = "#9fe3dc"
define gui.choice_button_text_idle_color = "#eaf4f7"
define gui.choice_button_text_hover_color = "#ffffff"
define gui.choice_button_text_insensitive_color = "#788494"
define gui.choice_button_text_size = 22

define config.rollback_length = 128
define config.default_fullscreen = False
define config.check_conflicting_properties = True
define config.default_text_cps = 42
init python:
    config.keymap["game_menu"] = ["K_ESCAPE", "K_MENU"]
    config.keymap["button_select"].append("K_SPACE")
    config.keymap["self_voicing"] = []
    config.keymap["clipboard_voicing"] = []
    renpy.clear_keymap_cache()
    config.keymap["rollback"] = [key for key in config.keymap["rollback"] if key != "mousedown_4"]
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("phone_shortcut")
    config.overlay_screens.append("messaging_delivery_clock")

init -10 python:
    if not hasattr(persistent, "reduce_motion"):
        persistent.reduce_motion = False

    def latest_menu_save():
        saves = renpy.list_saved_games(regexp=r"^(auto|quick|[0-9]+)-[0-9]+$", fast=False)
        if not saves:
            return None
        return max(saves, key=lambda entry: entry[3] or 0)[0]

    def menu_hover_sound():
        pass

    def menu_confirm_sound():
        pass

label before_main_menu:
    $ _preferences.self_voicing = False
    return

