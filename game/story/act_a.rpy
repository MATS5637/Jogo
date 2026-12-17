label act_a_intro:
    $ story_checkpoint = "trabalho-apresentado"
    c "Antes de liberarem vocês: os grupos do projeto já estão definidos. A apresentação fica para a semana que vem."
    c "O tema ainda vai ser acertado em conjunto. Por enquanto, pensem em como dividir tarefas e escolher materiais."
    "Um murmúrio atravessou a sala. Cadeiras arrastaram, alguém comemorou por ficar com os amigos."
    p "Grupo de quatro. Meu nome estava junto de três pessoas que eu ainda conhecia pouco."
    return

label act_a_group:
    show screen cast_portraits(["blonde", "popular", "gothic"])
    "Uma garota de óculos redondos fechou o caderno que tinha apoiado no colo. Um lápis escapou e rolou até o pé da mesa."
    l "Desculpa… esse lugar está livre? Posso anotar as ideias aqui."
    p "Claro. Você estava desenhando?"
    l "Só… tentando pensar. Às vezes a mão vai antes da ideia."
    "A garota ao lado puxou uma cadeira com facilidade, os acessórios tilintando de leve."
    v "Equipe de quatro. Posso organizar o grupo de mensagens depois, se ninguém se importar."
    "A última integrante tirou um fone de um ouvido, sem tirar os olhos do aparelho."
    g "Se o nome tiver emoji de foguete, eu saio."
    p "Anotado. Sem foguete."
    p "Acho que já temos nossa primeira decisão coletiva."
    hide screen cast_portraits
    return

label act_a_first_contact:
    $ story_checkpoint = "primeiras-conversas"
    show screen cast_portraits(["blonde", "popular", "gothic"])
    "Antes de a turma se dispersar, cada uma ficou por perto por um motivo diferente."
    l "Eu posso fazer os rascunhos visuais, se ajudar. Gosto de desenhar esquemas."
    v "Eu cuido das mensagens. E, se alguém tirar uma foto do grupo, pelo menos eu garanto que fique apresentável."
    g "Posso revisar a parte escrita. Não prometo gostar do tema, mas prometo encontrar os erros."
    menu:
        "Perguntar à garota loira sobre o caderno":
            p "Você desenha o quê, normalmente?"
            l "Pessoas. Lugares também. É mais fácil desenhar alguém do que explicar por que chamou minha atenção."
            $ add_affection("blonde", 1)
            "Ela percebeu que tinha falado demais e escondeu um sorriso atrás do caderno."
        "Agradecer à garota popular por organizar o grupo":
            p "Valeu por tomar a frente. Vai deixar tudo bem mais simples."
            v "Eu gosto quando as coisas ficam organizadas. E quando todo mundo participa, claro."
            $ add_affection("popular", 1)
            "Ela já estava digitando, mas ergueu os olhos para conferir se você tinha entendido."
        "Perguntar à garota gótica que jogo está ouvindo":
            p "Essa trilha é de algum jogo?"
            g "Talvez. Você reconheceu?"
            p "Ainda não. Mas agora fiquei curioso."
            g "Boa resposta. A maioria finge que conhece."
            $ add_affection("gothic", 1)
    hide screen cast_portraits
    "Em poucos minutos, as primeiras tarefas já estavam encaminhadas."
    return

label act_a_phone_intro:
    $ story_checkpoint = "celular-desbloqueado"
    v "Antes de criar o grupo, me passa seu número? É só para o projeto."
    p "Pode salvar este: 090-0000-0317. É fictício, claro."
    v "Salvei. Mandei uma mensagem para confirmar e já criei o grupo com todo mundo."
    $ messaging_initialize()
    "O celular vibrou. Akari apareceu primeiro nos contatos e, logo abaixo, estava o grupo do trabalho."
    "Na primeira visita ao aplicativo de mensagens, você vê uma explicação curta e faz um teste."
    $ phone_available = False
    $ phone_used_today = True
    $ phone_opened = True
    $ phone_launch()
    while not messaging_tutorial_done:
        call screen phone
    $ phone_opened = False
    "A conversa ainda era curta: combinar horário, dividir materiais e discutir o nome do grupo."
    return

label act_a_night_messages:
    $ story_checkpoint = "mensagens-sexta-noite"
    $ story_day = "sexta-feira"
    show screen painted_scene("bedroom", "SEXTA-FEIRA ? 21:08")
    "Mais tarde, em casa, o grupo continuava ativo. Akari tinha enviado novas mensagens sobre o trabalho."
    $ messaging_schedule_hook("friday_night")
    $ messaging_selected_conversation = "list"
    $ phone_launch()
    while not messaging_window_complete("friday_night"):
        call screen phone
    $ phone_available = False
    "A ?ltima resposta chegou junto de um convite privado para o dia seguinte."
    return

label act_a_route_choice:
    $ story_checkpoint = "aproximacao-escolhida"
    show screen painted_scene("hallway", "S?BADO ? MANH?")
    "No dia seguinte, voc? encontrou a garota que tinha chamado para combinar o passeio. A conversa da noite anterior j? tinha deixado o convite no ar."
    if route_choice == "blonde":
        show screen cast_portraits(["blonde"])
        l "Se ainda estiver de p?, podemos procurar refer?ncias para o trabalho."
        p "Claro. Vai ser bom ver seus desenhos quando voc? estiver pronta."
    elif route_choice == "popular":
        show screen cast_portraits(["popular"])
        v "Ainda vale o plano da papelaria. Eu fiz uma lista curta desta vez."
        p "Ent?o vamos conferir juntos."
    else:
        show screen cast_portraits(["gothic"])
        g "A loja de jogos abre daqui a pouco. Voc? ainda pode desistir."
        p "N?o parece que eu v? desistir."
    hide screen cast_portraits
    return

label act_a_saturday:
    $ story_day = "sábado"
    $ phone_used_today = False
    $ phone_available = False
    $ story_checkpoint = "compra-de-materiais"
    show screen painted_scene("store", "SÁBADO · 11:06")
    "No sábado, os quatro se encontraram na loja de materiais. A lista compartilhada já tinha sido editada tantas vezes que ninguém lembrava qual era a versão final."
    show screen cast_portraits(["blonde", "popular", "gothic"])
    v "A lista está no grupo. Marquei o que já encontramos."
    g "Pelo menos temos uma versão que todo mundo consegue ler."
    l "Eu posso marcar os itens que já encontramos. Assim ninguém compra duas vezes."
    v "Boa. E depois podemos tirar uma foto com o carrinho. Só se todo mundo quiser."
    p "Acho que estamos avançando."
    "Entre prateleiras, a tarefa pareceu menos uma obrigação. Cada um encontrou algo para fazer, e ninguém precisou fingir que sabia exatamente qual era o plano."
    if route_choice == "blonde":
        show screen painted_scene("library", "SÁBADO · MAIS TARDE · DESTINO PROVISÓRIO")
        show screen cast_portraits(["blonde"])
        l "A biblioteca fica no caminho. Se você não estiver com pressa… posso procurar umas referências para os desenhos do trabalho."
        p "Claro. A gente pode olhar com calma."
        "Ela abriu o caderno numa página de esboços, mas deixou que você escolhesse se queria ver."
    elif route_choice == "popular":
        show screen painted_scene("shop", "SÁBADO · MAIS TARDE · PASSEIO PROVISÓRIO")
        show screen cast_portraits(["popular"])
        v "Tem uma loja de maquiagem por aqui. Eu queria passar para buscar uma coisa. Quer vir comigo?"
        p "Vamos. Depois você me conta como escolhe o que usa."
        v "Fechado. E sem fotos sem permissão, combinado? Hoje eu estou escolhendo o ângulo."
        "Ela riu e guardou o celular antes de entrar."
    else:
        show screen painted_scene("game_shop", "SÁBADO · MAIS TARDE · PASSEIO PROVISÓRIO")
        show screen cast_portraits(["gothic"])
        g "A loja de jogos fica duas quadras daqui. Vou só olhar uma coisa."
        p "Posso ir junto?"
        g "Pode. Mas se você recomendar um jogo que nunca terminou, vou saber."
        "A conversa foi de jogos antigos a controles quebrados, sem pressa de preencher cada silêncio."
    hide screen cast_portraits
    $ story_checkpoint = "primeiro-passeio-concluido"
    return

label act_a_demo_end:
    $ story_day = "sábado"
    $ ending_demo_seen = True
    $ story_checkpoint = "fim-da-demonstracao"
    show screen painted_scene("courtyard", "SÁBADO · 16:42")
    "Na volta, o grupo ainda discutia o trabalho. A próxima semana parecia cheia, mas administrável."
    v "Na segunda mando minhas ideias para o grupo antes do almoço."
    p "Vou cobrar, então."
    g "Com horário e tudo?"
    v "Com horário e foto, se você permitir."
    l "Eu gostei de hoje. Foi bom não precisar decidir tudo de uma vez."
    p "A gente vai ajustando. Até segunda, então."
    "A despedida aconteceu entre planos para a semana e a luz morna do fim de tarde."
    show screen painted_scene("bedroom", "SÁBADO · 21:08")
    "Em casa, depois de um banho e de alguma coisa para comer, você finalmente se sentou. Uma mensagem privada chegou no celular."
    $ messaging_schedule_hook("saturday_night")
    $ messaging_selected_conversation = route_choice
    $ phone_launch()
    while not messaging_window_complete("saturday_night"):
        call screen phone
    $ phone_available = False
    "Demonstração do Ato A concluída."
    $ ending_demo_seen = True
    return

label act_a_followup_messages:
    $ story_checkpoint = "mensagens-semana-seguinte"
    $ phone_available = False
    $ phone_used_today = True
    "Os dias seguintes passaram entre aulas, tarefas pequenas e mensagens que o grupo deixou para depois."

    $ story_day = "terça-feira"
    show screen painted_scene("bedroom", "TERÇA-FEIRA · 21:12")
    $ messaging_schedule_hook("tuesday_night")
    $ phone_launch()
    call screen phone
    if not messaging_window_complete("tuesday_night"):
        "Ainda havia mensagens por responder. Você deixou o celular por perto enquanto a noite avançava."
    $ phone_available = False
    $ phone_used_today = True

    $ story_day = "quinta-feira"
    show screen painted_scene("bedroom", "QUINTA-FEIRA · 20:46")
    "Na quinta, uma nova notificação apareceu depois que você terminou as tarefas do dia."
    $ messaging_schedule_hook("thursday_night")
    $ phone_launch()
    call screen phone
    if not messaging_window_complete("thursday_night"):
        "A conversa podia esperar mais um pouco. Você manteve o celular ao alcance."
    $ phone_available = False
    $ phone_used_today = True

    $ story_day = "sexta-feira"
    show screen painted_scene("bedroom", "SEXTA-FEIRA · 21:16")
    "Na semana seguinte, o grupo voltou a conferir o material e a organizar o que faltava."
    $ messaging_schedule_hook("next_friday_night")
    $ phone_launch()
    call screen phone
    if not messaging_window_complete("next_friday_night"):
        "Algumas mensagens ficaram para depois."
    $ phone_available = False
    $ phone_used_today = True

    $ story_day = "sábado"
    show screen painted_scene("bedroom", "SÁBADO · 21:08")
    "No sábado à noite, uma conversa privada retomou o assunto no ritmo de vocês."
    $ messaging_schedule_hook("next_saturday_night")
    $ phone_launch()
    call screen phone
    if not messaging_window_complete("next_saturday_night"):
        "A conversa continuaria quando vocês tivessem tempo."
    $ phone_available = False
    $ phone_used_today = True
    return

