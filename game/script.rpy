## Ponto de entrada. O conteúdo de cada ato vive em arquivos separados.
label start:
    $ protagonist_name = renpy.input("Como você quer ser chamado?", length=24).strip()
    while not protagonist_name:
        $ protagonist_name = renpy.input("Erro: o nome não pode ficar em branco. Digite um nome:", length=24).strip()
    $ current_act = "A"
    $ story_day = "sexta-feira"
    $ story_checkpoint = "inicio"
    $ route_choice = None
    $ affection_blonde = 0
    $ affection_popular = 0
    $ affection_gothic = 0
    $ protagonist_tone = 0
    $ unlocked_apps = ["MSG", "Galeria", "Músicas"]
    $ unread_messages = 0
    $ phone_app = "home"
    $ phone_available = False
    $ phone_used_today = False
    $ phone_tab = "group"
    $ gallery_selection = None
    $ route_encountered = False
    $ ending_demo_seen = False

    scene black
    show screen painted_scene("classroom", "SEXTA-FEIRA · 09:17")
    with dissolve
    "O ventilador no teto girava com a determinação de quem já tinha desistido de refrescar qualquer pessoa."
    "Na janela, o pátio seguia seu próprio ritmo: passos, vozes distantes e o sinal que ainda não era para tocar."
    p "Sexta-feira. Eu só precisava chegar até o fim da aula sem esquecer o que tinha vindo fazer aqui."

    call act_a_intro
    call act_a_group
    call act_a_first_contact
    call act_a_phone_intro
    call act_a_route_choice
    call act_a_saturday
    call act_a_demo_end
    return

