screen phone_shortcut():
    if phone_available and not phone_used_today:
        key "K_TAB" action [SetVariable("phone_used_today", True), SetVariable("phone_available", False), Show("phone")]

screen quick_menu():
    if not main_menu and not renpy.get_screen("phone"):
        hbox:
            xalign 0.985
            yalign 0.985
            spacing 8
            if phone_available and not phone_used_today:
                textbutton "CELULAR  [unread_messages]" action [SetVariable("phone_used_today", True), SetVariable("phone_available", False), Show("phone")] style "small_utility_button"
            textbutton "SALVAR" action ShowMenu("save") style "small_utility_button"

screen phone():
    modal True
    zorder 200
    key "K_TAB" action Return()
    add Solid("#08111ddd")
    frame:
        xalign 0.5 yalign 0.5
        xmaximum 1080 ymaximum 690
        xfill True yfill True
        background Frame(Solid("#111c2c"), 18, 18)
        padding (26, 20)
        vbox:
            spacing 14
            hbox:
                xfill True
                text "ENTRE LINHAS OS   ·   MÁQUINA VIRTUAL VM-01" size 17 color "#91a7be" bold True
                null width 0 xfill True
                text "09:41  ·  SÁBADO" size 15 color "#8ad8d0"
                textbutton "DESLIGAR  ×" action Return() style "small_utility_button" id "phone_close"
            hbox:
                spacing 20
                frame:
                    xsize 235 yfill True
                    background Solid("#101a29")
                    padding (15, 17)
                    vbox:
                        spacing 8
                        text "VM-01  /  ONLINE" size 18 color "#8ad8d0" bold True
                        text "Área de trabalho local" size 14 color "#9cacbf"
                        null height 8
                        textbutton "▦   Área de trabalho" action SetVariable("phone_app", "home") style "phone_nav_button" id "phone_home"
                        textbutton "◉   Mensagens" action [SetVariable("phone_app", "MSG"), SetVariable("unread_messages", 0)] style "phone_nav_button" id "phone_msg"
                        textbutton "▧   Galeria" action SetVariable("phone_app", "Galeria") style "phone_nav_button" id "phone_gallery"
                        textbutton "♫   Música" action SetVariable("phone_app", "Músicas") style "phone_nav_button" id "phone_music"
                        textbutton "▣   Joguinho" action SetVariable("phone_app", "Jogo") style "phone_nav_button" id "phone_game"
                        null height 8
                        text "SISTEMA" size 13 color "#72849c" bold True
                        text "Sessão isolada · segura" size 14 color "#a8b5c6"
                frame:
                    xfill True yfill True
                    background Solid("#0d1725")
                    padding (24, 20)
                    if phone_app == "home":
                        use phone_home
                    elif phone_app == "MSG":
                        use messaging_app
                    elif phone_app == "Galeria":
                        use gallery_app
                    elif phone_app == "Músicas":
                        use music_app
                    elif phone_app == "Jogo":
                        use simple_game

screen phone_home():
    vbox:
        spacing 12
        text "Área de trabalho" size 31 color "#f0f2f7" bold True
        text "Aplicativos da máquina virtual · sessão local" size 15 color "#9cacbf"
        grid 4 2:
            spacing 10
            use app_tile("Mensagens", "◉", "2 novas", "#2e77a0", "MSG")
            use app_tile("Galeria", "▧", "4 imagens", "#8b6179", "Galeria")
            use app_tile("Música", "♫", "4 faixas", "#657b9f", "Músicas")
            use app_tile("Joguinho", "▣", "Clique × 10", "#398b78", "Jogo")
            use decorative_tile("Arquivos", "▤", "Em construção")
            use decorative_tile("Navegador", "◎", "Sem conexão")
            use decorative_tile("Terminal", ">_", "Acesso bloqueado")
            use decorative_tile("Configurações", "⚙", "Indisponível")
        frame:
            xfill True
            background Solid("#17263a")
            padding (14, 11)
            vbox:
                spacing 4
                text "VM-01  ·  CONECTADA" size 12 color "#8ad8d0" bold True
                text "Arquivos e mensagens sincronizados com o grupo." size 14 color "#e3e9f1"

screen app_tile(title, glyph, note, tint, app):
    button:
        xsize 175 ysize 158
        background Solid("#19283b")
        hover_background Solid("#243a50")
        action [SetVariable("phone_app", app), If(app == "MSG", SetVariable("unread_messages", 0), NullAction())]
        vbox:
            xalign 0.5 yalign 0.5 spacing 7
            text glyph size 37 color tint xalign 0.5
            text title size 19 color "#f0f2f7" xalign 0.5 bold True
            text note size 14 color "#a6b5c8" xalign 0.5

screen decorative_tile(title, glyph, note):
    frame:
        xsize 175 ysize 158
        background Solid("#141f2e")
        padding (8, 8)
        vbox:
            xalign 0.5 yalign 0.5 spacing 7
            text glyph size 37 color "#53657a" xalign 0.5
            text title size 18 color "#8a98aa" xalign 0.5 bold True
            text note size 13 color "#65758a" xalign 0.5

screen simple_game():
    vbox:
        xfill True
        yfill True
        spacing 16
        text "JOGUINHO // CLICK TEST" size 25 color "#b5f2e8" bold True
        text "Um pequeno teste de reflexo da VM. Clique no alvo dez vezes." size 16 color "#aab7c8"
        frame:
            xfill True
            yfill True
            background Solid("#101a29")
            vbox:
                xalign 0.5 yalign 0.5 spacing 15
                text ("VOCÊ CONSEGUIU!" if minigame_clicks >= 10 else "ALVOS: [minigame_clicks] / 10") size 24 color "#a5e9df" bold True xalign 0.5
                button:
                    xysize (270, 100)
                    background Solid("#247965")
                    hover_background Solid("#35a58b")
                    action SetVariable("minigame_clicks", min(10, minigame_clicks + 1))
                    text ("VITÓRIA ✓" if minigame_clicks >= 10 else "CLIQUE AQUI!") size 24 color "#ffffff" bold True xalign 0.5 yalign 0.5
                textbutton "REINICIAR" action SetVariable("minigame_clicks", 0) style "inline_action_button" xalign 0.5

screen messaging_app():
    hbox:
        spacing 16
        vbox:
            xsize 205 spacing 6
            text "CONVERSAS" size 14 color "#8ad8d0" bold True
            textbutton "●  Trabalho de grupo" action SetVariable("phone_tab", "group") style "conversation_button"
            textbutton "○  [blonde_name]" action SetVariable("phone_tab", "blonde") style "conversation_button"
            textbutton "○  [popular_name]" action SetVariable("phone_tab", "popular") style "conversation_button"
            textbutton "○  [gothic_name]" action SetVariable("phone_tab", "gothic") style "conversation_button"
        vbox:
            xfill True spacing 8
            if phone_tab == "group":
                text "Trabalho de grupo     ·     4 participantes" size 19 color "#f0f2f7" bold True
                text "HOJE · 09:38" size 13 color "#71849a" xalign 0.5
                use chat_bubble("popular", "Criei o grupo. Sugestões de nome?", "09:32", False)
                use chat_bubble("gothic", "Isso parece uma ameaça.", "09:35", False)
                use chat_bubble("blonde", "Posso mandar umas ideias quando fizer os rascunhos?", "09:36", False)
                use chat_bubble(protagonist_name, "Claro. A gente decide junto.", "09:38", True)
                null height 4
                text "RESPOSTA RÁPIDA" size 13 color "#71849a" bold True
                hbox:
                    spacing 8
                    textbutton "Eu organizo os materiais." action Function(_phone_reply, "group") style "reply_button"
                    textbutton "Mando referências depois." action [Function(_phone_reply, "group"), SetVariable("affection_blonde", affection_blonde + 1)] style "reply_button"
            else:
                $ contact = {"blonde": blonde_name, "popular": popular_name, "gothic": gothic_name}[phone_tab]
                text "[contact]     ·     conversa privada" size 19 color "#f0f2f7" bold True
                text "HOJE · 09:40" size 13 color "#71849a" xalign 0.5
                if phone_tab == "blonde":
                    use chat_bubble(contact, "O desenho ficou meio torto, mas posso mostrar depois.", "09:37", False)
                    use chat_bubble(protagonist_name, "Sem pressa. Estou curioso para ver quando quiser.", "09:39", True)
                elif phone_tab == "popular":
                    use chat_bubble(contact, "Enviei a foto do corredor. Ficou melhor do que eu esperava.", "09:37", False)
                    use chat_bubble(protagonist_name, "A luz ajudou. E você escolheu o ângulo.", "09:39", True)
                else:
                    use chat_bubble(contact, "A faixa que eu falei: Luz de fim de tarde.", "09:37", False)
                    use chat_bubble(protagonist_name, "Vou ouvir no caminho.", "09:39", True)
                text "Mensagens fictícias de demonstração." size 14 color "#71849a"

screen chat_bubble(sender, message, time, own=False):
    hbox:
        xfill True
        if own:
            null width 35
        frame:
            xmaximum 470
            background Solid("#226c88" if own else "#1d2c40")
            padding (13, 9)
            vbox:
                spacing 3
                text sender size 13 color ("#b4d9ff" if own else "#8ad8d0") bold True
                text message size 17 color "#edf3f7"
                text time size 12 color "#b1c8d2" xalign 1.0
        if not own:
            null width 35

screen gallery_app():
    vbox:
        spacing 12
        text "GALERIA" size 25 color "#f0f2f7" bold True
        text "Imagens compartilhadas · 4 itens" size 15 color "#9cacbf"
        if gallery_selection is not None:
            $ item = GALLERY_ITEMS[gallery_selection]
            frame:
                xfill True ysize 295
                background Solid(item[2])
                padding (24, 20)
                vbox:
                    yalign 0.5 spacing 10
                    text "▧" size 62 color "#ffffffaa" xalign 0.5
                    text item[0] size 25 color "#ffffff" xalign 0.5 bold True
                    text item[1] size 17 color "#f7edf0" xalign 0.5
            textbutton "‹ Todas as imagens" action SetVariable("gallery_selection", None) style "inline_action_button"
        else:
            grid 2 2:
                spacing 10
                for i, item in enumerate(GALLERY_ITEMS):
                    button:
                        xsize 260 ysize 135
                        background Solid(item[2])
                        hover_background Solid("#a1aaa9")
                        action SetVariable("gallery_selection", i)
                        vbox:
                            xalign 0.5 yalign 0.5 spacing 5
                            text "▧" size 28 color "#ffffffcc" xalign 0.5
                            text item[0] size 17 color "#ffffff" xalign 0.5 bold True
                            text "ABRIR  ›" size 12 color "#f1e8e8" xalign 0.5
            text "Miniaturas coloridas são placeholders substituíveis por arte final." size 13 color "#71849a"

screen music_app():
    vbox:
        spacing 12
        text "MÚSICAS" size 25 color "#f0f2f7" bold True
        text "Biblioteca pessoal · sem áudio incluído" size 15 color "#9cacbf"
        frame:
            xfill True ysize 145
            background Solid("#293654")
            vbox:
                xalign 0.5 yalign 0.5 spacing 4
                text "♫" size 39 color "#c4b5fd" xalign 0.5
                text "[selected_track]" size 21 color "#ffffff" xalign 0.5 bold True
                text "Demonstração visual · 00:42 / --:--" size 14 color "#c6cad8" xalign 0.5
        text "TOCADAS RECENTEMENTE" size 13 color "#8ad8d0" bold True
        for title, detail in PHONE_TRACKS:
            textbutton "♫   [title]     ·     [detail]" action SetVariable("selected_track", title) style "track_button"
        text "O estado de reprodução é demonstrativo; arquivos de áudio podem ser adicionados depois." size 13 color "#71849a"

init python:
    def _phone_reply(kind, message=None):
        global unread_messages
        unread_messages = 0

