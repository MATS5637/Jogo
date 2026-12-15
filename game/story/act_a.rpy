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
    v "Pronto. Criei o grupo. Mandei uma mensagem só para confirmar que todo mundo entrou."
    $ unread_messages = 2
    "O celular vibrou uma vez. O grupo novo apareceu no topo da tela."
    "Para a demonstração do grupo, você confere a conversa no celular."
    $ phone_available = False
    $ phone_used_today = True
    $ phone_opened = True
    call screen phone
    $ phone_opened = False
    "A conversa ainda era curta: combinar horário, dividir materiais, e uma discussão séria sobre o nome do grupo."
    return

label act_a_route_choice:
    $ story_checkpoint = "aproximacao-escolhida"
    show screen painted_scene("hallway", "SEXTA-FEIRA · FIM DA AULA")
    "No corredor, o grupo se desfez aos poucos. As três garotas ficaram perto do mural, ainda conversando sobre o trabalho."
    menu:
        "Acompanhar a garota loira até a saída":
            $ set_main_route("blonde")
            show screen cast_portraits(["blonde"])
            p "Você comentou dos desenhos. Se quiser, pode mostrar quando estiver à vontade."
            l "Obrigada por não pedir para ver agora. Eu… talvez mostre um dos rascunhos depois."
            $ add_affection("blonde", 1)
            "Ela caminhou ao seu lado, segurando o caderno com menos força."
        "Ajudar a garota popular a registrar o grupo":
            $ set_main_route("popular")
            show screen cast_portraits(["popular"])
            v "Foto de equipe antes de todo mundo fugir? Você pode segurar o celular. Eu quero garantir que apareçam todos."
            p "Você sempre registra tudo?"
            v "Momentos bons passam rápido. Gosto de poder voltar neles."
            $ add_affection("popular", 1)
        "Perguntar à garota gótica sobre a música":
            $ set_main_route("gothic")
            show screen cast_portraits(["gothic"])
            p "Se você me mandar o nome da faixa, eu escuto depois."
            g "Mando. Só não avalia antes de ouvir inteira."
            p "Combinado."
            $ add_affection("gothic", 1)
    hide screen cast_portraits
    "As outras duas continuaram trocando ideias sobre o trabalho enquanto vocês se despediam."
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
    "Em casa, depois de um banho e de alguma coisa para comer, você finalmente se sentou. O grupo ainda estava ativo no computador do celular."
    $ phone_available = True
    "Agora, à noite, dá para conferir o celular uma vez antes de dormir."
    "Demonstração do Ato A concluída."
    menu:
        "Abrir o celular" if phone_available and not phone_used_today:
            $ phone_used_today = True
            $ phone_available = False
            call screen phone
        "Salvar e voltar ao menu":
            $ renpy.save("demo_checkpoint", "Fim da demonstração")
            "O progresso foi salvo no slot rápido da demonstração. Você também pode usar ESC para abrir os menus de salvar e carregar."
    return

