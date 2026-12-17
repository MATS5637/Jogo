## Estado serializavel: conversas, contatos, historico e progresso das sessoes.
default messaging_initialized = False
default messaging_contacts = []
default messaging_history = {}
default messaging_unread = {}
default messaging_added_contacts = []
default messaging_unlocked_sessions = []
default messaging_session_state = {}
default messaging_active_session = None
default messaging_tutorial_done = False
default messaging_selected_conversation = "list"
default messaging_last_tie_break = None

define PHONE_CONTACT_INFO = {
    "popular": {"name": "Akari", "number": "090-4102-1706"},
    "blonde": {"name": "Nanami", "number": "090-5831-2409"},
    "gothic": {"name": "Rei", "number": "090-7264-3915"},
    "mother": {"name": "Mãe", "number": "090-0000-0101"},
    "friend": {"name": "Amigo", "number": "090-0000-0202"},
    "group": {"name": "Grupo do trabalho", "number": ""},
}

define PHONE_TUTORIAL_CHOICES = (
    ("Desenhar", "Eu gosto de ver como uma ideia ganha forma.", "Nanami: Eu também. Posso mostrar um rascunho depois."),
    ("Organizar", "Gosto quando todo mundo consegue participar.", "Akari: Então vou manter o grupo em ordem."),
    ("Jogar", "Prefiro descobrir as coisas no meu ritmo.", "Rei: Justo. Sem tutorial obrigatório."),
)

## Dados do minigame ficam separados das telas. Cada rodada tem exatamente 3 opções.
define PHONE_MESSAGE_SESSIONS = {
    "friday_night": {
        "conversation": "group",
        "rounds": [
            {"incoming": [("Akari", "Chegaram em casa bem? Estou organizando o que falta do projeto.")], "choices": [
                ("Organizar", "Posso montar uma lista simples para ninguém se perder.", "Akari: Perfeito. Eu reviso e mando no grupo.", (0, 2, 0)),
                ("Desenhar", "Podemos começar com os rascunhos da Nanami.", "Nanami: S-se não tiver problema, eu mando um estudo.", (2, 0, 0)),
                ("Revisar", "Eu leio tudo com calma antes de decidir.", "Rei: Finalmente alguém que não responde no impulso.", (0, 0, 2))]},
            {"incoming": [("Nanami", "Qual parte do trabalho parece mais interessante para vocês?")], "choices": [
                ("Cores", "As cores e o clima que elas criam.", "Nanami: Eu também penso primeiro nisso.", (2, 0, 0)),
                ("Fotos", "Registrar o processo pode render boas lembranças.", "Akari: Já gostei dessa parte.", (0, 2, 0)),
                ("Ideias", "Quero ver como as ideias se encaixam.", "Rei: Resposta razoável. Ainda sem prometer foguetes.", (0, 0, 2))]},
            {"incoming": [("Rei", "Precisamos escolher um nome para o grupo. Sem emoji de foguete."), ("Akari", "Anotei essa regra em destaque.")], "choices": [
                ("Janela", "Janela do fim da tarde.", "Nanami: Parece bonito... e calmo.", (2, 0, 0)),
                ("Equipe", "Equipe em andamento. Direto e fácil de achar.", "Akari: Prático. Vou colocar como nome provisório.", (0, 2, 0)),
                ("Sem nome", "Deixar sem nome até surgir algo melhor.", "Rei: A primeira decisão sensata da noite.", (0, 0, 2))]},
            {"incoming": [("Akari", "Quando vocês trabalham em grupo, preferem dividir tudo ou fazer juntos?")], "choices": [
                ("Juntos", "Fazer uma parte juntos ajuda a manter a mesma direção.", "Nanami: Assim eu consigo pedir opinião sem interromper.", (2, 0, 1)),
                ("Dividir", "Cada pessoa pode cuidar do que faz melhor.", "Akari: E eu acompanho os prazos. Combina comigo.", (0, 2, 0)),
                ("Alternar", "A gente pode alternar e revisar o trabalho um do outro.", "Rei: Justo. Ninguém fica preso numa tarefa só.", (0, 0, 2))]},
            {"incoming": [("Nanami", "Eu costumo desenhar quando preciso organizar a cabeça."), ("Rei", "Eu jogo. Cada uma com seu método.")], "choices": [
                ("Caderno", "Se quiser, pode mostrar um desenho quando estiver pronta.", "Nanami: Obrigada por não me apressar.", (2, 0, 0)),
                ("Registro", "Eu gosto de guardar coisas que marcaram o dia.", "Akari: Então vou escolher bem as fotos do grupo.", (0, 2, 0)),
                ("Jogo", "Que tipo de jogo ajuda a desligar um pouco?", "Rei: Depende. Mas pelo menos ninguém pede para eu sorrir.", (0, 0, 2))]},
            {"incoming": [("Akari", "Amanhã vou passar na papelaria. Alguém quer companhia?")], "choices": [
                ("Referências", "Posso acompanhar a Nanami para procurar material de desenho.", "Nanami: Se você não se importar de olhar cadernos...", (2, 0, 0)),
                ("Papelaria", "Eu posso ajudar você a conferir a lista.", "Akari: Fechado. Companhia e lista organizada.", (0, 2, 0)),
                ("Jogos", "Depois da papelaria, queria olhar a loja de jogos.", "Rei: Isso parece um plano aceitável.", (0, 0, 2))]},
        ]},
    "saturday_night": {"conversation": "route", "rounds": [
        {"incoming": [("route", "O dia foi mais tranquilo do que eu esperava. O que ficou na sua cabeça?")], "choices": [
            ("Detalhe", "Uma coisa pequena que você comentou.", "Ela ficou contente por você ter prestado atenção.", (2, 1, 1)),
            ("Foto", "A foto que o grupo tirou no caminho.", "Ela respondeu com um emoji discreto.", (1, 2, 1)),
            ("Silêncio", "Foi bom não precisar preencher cada silêncio.", "Ela pareceu aliviada com a sinceridade.", (1, 1, 2))]},
        {"incoming": [("route", "Semana que vem ainda parece longe. Você costuma planejar tudo?")], "choices": [
            ("Caderno", "Anoto o que não quero esquecer.", "Ela compartilhou um pouco mais do que costuma anotar.", (2, 0, 1)),
            ("Agenda", "Gosto de combinar as coisas com antecedência.", "Ela disse que isso torna os planos mais fáceis.", (0, 2, 1)),
            ("Improviso", "Prefiro deixar espaço para mudar de ideia.", "Ela aprovou a falta de pressa.", (1, 0, 2))]},
        {"incoming": [("route", "Obrigada por hoje. Foi bom dividir esse tempo.")], "choices": [
            ("Desenhar", "Também gostei. Quero ver seu próximo desenho.", "Ela respondeu que talvez mostre em breve.", (2, 0, 0)),
            ("Repetir", "Podemos repetir quando você quiser.", "Ela mandou uma resposta animada.", (0, 2, 0)),
            ("Jogar", "Na próxima, você escolhe o jogo ou o lugar.", "Ela aceitou, fingindo que não ficou feliz.", (0, 0, 2))]}]},
    ## Conteúdo e ganchos para cenas futuras; domingo permanece bloqueado.
    "tuesday_night": {"conversation": "group", "rounds": [
        {"incoming": [("Akari", "Como foi o começo da semana?")], "choices": [("Rotina", "Estou entrando no ritmo.", "Akari: Vou cobrar a lista depois.", (0,2,0)), ("Desenho", "Tentei rascunhar uma ideia.", "Nanami: Posso trocar referências.", (2,0,0)), ("Descanso", "Tirei um tempo para descansar.", "Rei: Decisão subestimada.", (0,0,2))]},
        {"incoming": [("Nanami", "Consegui terminar um esboço pequeno.")], "choices": [("Mostrar", "Se estiver confortável, eu gostaria de ver.", "Nanami: Talvez eu mande uma foto depois.", (2,0,0)), ("Elogiar", "Você parece estar avançando bem.", "Akari: Incentivo registrado.", (0,2,0)), ("Perguntar", "O que você desenhou?", "Rei: Pergunta direta. Boa.", (0,0,2))]},
        {"incoming": [("Rei", "Alguém terminou aquele jogo que mencionei?")], "choices": [("Curioso", "Ainda não, mas quero saber mais.", "Nanami: Eu também fiquei curiosa.", (1,0,1)), ("Organizar", "Posso anotar o nome na lista.", "Akari: Eu organizo a lista.", (0,2,0)), ("Desafio", "Me manda o nome. Vou tentar sem guia.", "Rei: Agora ficou interessante.", (0,0,2))]}]},
    "thursday_night": {"conversation": "group", "rounds": [
        {"incoming": [("Akari", "A apresentação está chegando. Como está o material?")], "choices": [("Rascunho", "Posso revisar os desenhos com Nanami.", "Nanami: Isso ajudaria bastante.", (2,0,0)), ("Checklist", "Eu confiro o que falta na lista.", "Akari: Já estou abrindo a planilha.", (0,2,0)), ("Texto", "Vou reler a parte escrita.", "Rei: Revisão cuidadosa evita retrabalho.", (0,0,2))]},
        {"incoming": [("Rei", "Apresentar na frente da sala é uma ideia questionável.")], "choices": [("Apoio", "A gente pode dividir as falas.", "Nanami: Assim fica menos assustador.", (2,0,0)), ("Prática", "Podemos ensaiar uma vez juntos.", "Akari: Eu marco um horário.", (0,2,0)), ("Honesto", "Também fico nervoso. Vamos resolver no caminho.", "Rei: Resposta aceitável.", (0,0,2))]},
        {"incoming": [("Nanami", "Obrigada por ajudarem com o desenho.")], "choices": [("Cuidado", "Seu trabalho merece tempo e cuidado.", "Nanami: Fico feliz que você pense assim.", (2,0,0)), ("Equipe", "O grupo está funcionando bem.", "Akari: Eu sabia que a organização ajudaria.", (0,2,0)), ("Mérito", "Você fez a parte mais difícil.", "Rei: Reconhecer o trabalho dos outros. Bom.", (0,0,2))]}]},
    "next_friday_night": {"conversation": "group", "rounds": [
        {"incoming": [("Akari", "Amanhã apresentamos. Algum ajuste de última hora?")], "choices": [("Calma", "Vamos revisar sem tentar mudar tudo.", "Nanami: Isso me deixa mais tranquila.", (2,0,0)), ("Plano", "Confiro a ordem e os materiais.", "Akari: Já está quase tudo pronto.", (0,2,0)), ("Texto", "Leio a versão final mais uma vez.", "Rei: Melhor do que improvisar citações.", (0,0,2))]},
        {"incoming": [("Nanami", "Ainda estou nervosa com a apresentação.")], "choices": [("Apoio", "Você não precisa fazer isso sozinha.", "Nanami: Obrigada. Vou lembrar disso.", (2,0,0)), ("Confiança", "Seu material está muito bem preparado.", "Akari: E vamos estar todos lá.", (0,2,0)), ("Prática", "Podemos repassar sua parte uma vez.", "Rei: Ensaio curto. Sem drama.", (0,0,2))]},
        {"incoming": [("Rei", "Se alguém esquecer a fala, eu improviso. Talvez.")], "choices": [("Combinar", "A gente pode combinar um sinal para ajudar.", "Nanami: Isso seria bom.", (2,0,0)), ("Registrar", "Vou deixar a ordem das falas anotada.", "Akari: Enviei a versão final.", (0,2,0)), ("Improviso", "Se acontecer, a gente continua junto.", "Rei: Certo. Sem pânico coletivo.", (0,0,2))]}]},
    "next_saturday_night": {"conversation": "route", "rounds": [
        {"incoming": [("route", "Agora que a apresentação passou, o que você quer fazer?")], "choices": [("Caderno", "Quero ver o que você anda desenhando.", "Ela disse que pode mostrar um estudo novo.", (2,0,0)), ("Passeio", "Podemos escolher um lugar e tirar algumas fotos.", "Ela já começou a sugerir lugares.", (0,2,0)), ("Jogo", "Quero jogar alguma coisa com você.", "Ela respondeu com o nome de um jogo.", (0,0,2))]},
        {"incoming": [("route", "Foi estranho ver o projeto finalmente pronto.")], "choices": [("Orgulho", "Você pode se orgulhar do que fez.", "Ela agradeceu, mais aberta do que antes.", (2,0,0)), ("Memória", "Vou guardar as fotos desse dia.", "Ela gostou de ouvir isso.", (0,2,0)), ("Alívio", "Eu gostei de poder relaxar depois.", "Ela concordou sem pressa.", (0,0,2))]},
        {"incoming": [("route", "A gente continua se falando, certo?")], "choices": [("Sempre", "Quando quiser conversar, estou por aqui.", "Ela respondeu com um sorriso discreto.", (2,0,0)), ("Planos", "Sim. Ainda temos muitos planos pela frente.", "Ela mandou um emoji animado.", (0,2,0)), ("Sem pressa", "Sim. Sem pressa e sem obrigação.", "Ela apreciou a honestidade.", (0,0,2))]}]},
}

init python:
    def messaging_initialize():
        global messaging_initialized, messaging_contacts, messaging_history, messaging_unread
        if messaging_initialized:
            return
        messaging_contacts = ["popular", "group", "mother", "friend"]
        messaging_history = {
            "popular": [
                {"sender": "Akari", "text": "Oi! Salvei seu contato para o projeto. Aqui é a Akari.", "time": "09:28", "own": False},
                {"sender": "Akari", "text": "Criei o grupo do trabalho e adicionei todo mundo.", "time": "09:31", "own": False}],
            "group": [
                {"sender": "Akari", "text": "Grupo criado. Agora ninguém perde os materiais.", "time": "09:32", "own": False},
                {"sender": "Rei", "text": "Regra um: sem nome com foguete.", "time": "09:35", "own": False},
                {"sender": "Nanami", "text": "Posso mandar meus rascunhos quando terminar.", "time": "09:36", "own": False}],
            "mother": [
                {"sender": protagonist_name, "text": "Cheguei bem. A aula acabou agora.", "time": "08:12", "own": True},
                {"sender": protagonist_name, "text": "Vou voltar depois de combinar o trabalho.", "time": "08:14", "own": True}],
            "friend": [
                {"sender": protagonist_name, "text": "Entrei num grupo novo para o projeto.", "time": "07:51", "own": True},
                {"sender": protagonist_name, "text": "Depois te conto como foi.", "time": "07:52", "own": True}]}
        messaging_unread = {"popular": 2, "group": 3, "mother": 0, "friend": 0}
        messaging_initialized = True

    def messaging_append(conversation, sender, message, own=False):
        global unread_messages
        messaging_initialize()
        item = {"sender": sender, "text": message, "time": "21:08" if story_day == "sábado" else "09:40", "own": own}
        messaging_history.setdefault(conversation, []).append(item)
        if not own and conversation != messaging_selected_conversation:
            messaging_unread[conversation] = messaging_unread.get(conversation, 0) + 1
            unread_messages += 1

    def messaging_conversation_for_session(session_id):
        conversation = PHONE_MESSAGE_SESSIONS[session_id]["conversation"]
        if conversation == "route":
            return route_choice or "popular"
        return conversation

    def messaging_add_contact(contact):
        global messaging_contacts, messaging_added_contacts
        messaging_initialize()
        if contact not in messaging_contacts:
            messaging_contacts.append(contact)
        if contact not in messaging_added_contacts:
            messaging_added_contacts.append(contact)

    def messaging_unlock_session(session_id):
        global messaging_unlocked_sessions, messaging_active_session, messaging_session_state, phone_available, phone_used_today
        if session_id not in PHONE_MESSAGE_SESSIONS:
            return False
        if messaging_session_state.get(session_id, {}).get("complete", False):
            return False
        if session_id not in messaging_unlocked_sessions:
            messaging_unlocked_sessions.append(session_id)
        messaging_session_state.setdefault(session_id, {"round": 0, "seeded": [], "complete": False, "score": {"blonde": 0, "popular": 0, "gothic": 0}})
        messaging_active_session = session_id
        phone_available = True
        phone_used_today = False
        messaging_seed_current_round()
        return True

    def messaging_current_round():
        session_id = messaging_active_session
        if not session_id or session_id not in PHONE_MESSAGE_SESSIONS:
            return None
        state = messaging_session_state.setdefault(session_id, {"round": 0, "seeded": [], "complete": False, "score": {"blonde": 0, "popular": 0, "gothic": 0}})
        rounds = PHONE_MESSAGE_SESSIONS[session_id]["rounds"]
        index = state["round"]
        if state["complete"] or index >= len(rounds):
            return None
        return rounds[index]

    def messaging_seed_current_round():
        session_id = messaging_active_session
        current = messaging_current_round()
        if current is None:
            return
        state = messaging_session_state[session_id]
        index = state["round"]
        key = "%s:%d" % (session_id, index)
        if key not in state["seeded"]:
            conversation = messaging_conversation_for_session(session_id)
            for sender, message in current["incoming"]:
                if sender == "route":
                    sender = PHONE_CONTACT_INFO.get(route_choice, PHONE_CONTACT_INFO["popular"])["name"]
                messaging_append(conversation, sender, message)
            state["seeded"].append(key)

    def messaging_submit_choice(option_index):
        global messaging_active_session, messaging_tutorial_done, route_choice, phone_available, phone_used_today
        session_id = messaging_active_session
        current = messaging_current_round()
        if current is None or option_index not in (0, 1, 2):
            return
        state = messaging_session_state[session_id]
        word, sent, reply, scores = current["choices"][option_index]
        conversation = messaging_conversation_for_session(session_id)
        messaging_append(conversation, protagonist_name, "%s — %s" % (word, sent), True)
        if session_id == "tutorial":
            responder = ("Nanami", "Akari", "Rei")[option_index]
        elif PHONE_MESSAGE_SESSIONS[session_id]["conversation"] == "route" and route_choice:
            responder = PHONE_CONTACT_INFO[route_choice]["name"]
        else:
            responder = ("Nanami", "Akari", "Rei")[max(range(3), key=lambda i: scores[i])]
        messaging_append(conversation, responder, reply)
        add_affection("blonde", scores[0])
        add_affection("popular", scores[1])
        add_affection("gothic", scores[2])
        for i, route in enumerate(("blonde", "popular", "gothic")):
            state["score"][route] += scores[i]
        state["last_choice"] = option_index
        state["round"] += 1
        if state["round"] >= len(PHONE_MESSAGE_SESSIONS[session_id]["rounds"]):
            state["complete"] = True
            if session_id == "tutorial":
                messaging_tutorial_done = True
                messaging_active_session = None
            elif session_id == "friday_night":
                messaging_finish_friday()
            else:
                messaging_active_session = None
                phone_available = False
                phone_used_today = True
        else:
            messaging_seed_current_round()

    def messaging_finish_friday():
        global route_choice, messaging_last_tie_break, messaging_active_session, phone_available, phone_used_today
        state = messaging_session_state["friday_night"]
        scores = state["score"]
        high = max(scores.values())
        tied = [key for key in ("blonde", "popular", "gothic") if scores[key] == high]
        ## Empate: maior peso da ultima resposta; persistindo, ordem fixa Nanami, Akari, Rei.
        recent = PHONE_MESSAGE_SESSIONS["friday_night"]["rounds"][-1]["choices"]
        last_scores = recent[state.get("last_choice", 0)][3]
        recent_high = max(last_scores)
        recent_routes = [key for i, key in enumerate(("blonde", "popular", "gothic")) if last_scores[i] == recent_high and recent_high > 0]
        winner = next((key for key in recent_routes if key in tied), tied[0])
        messaging_last_tie_break = "Maior pontuação total; empate pela última resposta; persistindo, Nanami > Akari > Rei."
        route_choice = winner
        set_main_route(winner)
        invites = {
            "blonde": "Se você quiser, amanhã podemos procurar referências juntos.",
            "popular": "Amanhã vou passar na papelaria. Quer vir comigo?",
            "gothic": "A loja de jogos fica aberta amanhã. Se quiser, pode ir junto."}
        messaging_append(winner, PHONE_CONTACT_INFO[winner]["name"], invites[winner])
        messaging_active_session = None
        phone_available = False
        phone_used_today = True

    def messaging_select_conversation(conversation):
        global messaging_selected_conversation
        messaging_initialize()
        messaging_selected_conversation = conversation
        messaging_unread[conversation] = 0
        if messaging_active_session and messaging_conversation_for_session(messaging_active_session) == conversation:
            messaging_seed_current_round()

    def messaging_begin_tutorial():
        global messaging_active_session
        if messaging_tutorial_done or messaging_active_session:
            return
        if "tutorial" not in PHONE_MESSAGE_SESSIONS:
            PHONE_MESSAGE_SESSIONS["tutorial"] = {"conversation": "group", "rounds": [{
                "incoming": [("Akari", "Em algumas conversas, você escolhe uma palavra. Isso influencia como cada garota vê você.")],
                "choices": [(x[0], x[1], x[2], (0, 0, 0)) for x in PHONE_TUTORIAL_CHOICES]}]}
        messaging_session_state.setdefault("tutorial", {"round": 0, "seeded": [], "complete": False, "score": {"blonde": 0, "popular": 0, "gothic": 0}})
        messaging_active_session = "tutorial"
        messaging_seed_current_round()

    def messaging_schedule_hook(session_id):
        """Chamar nos checkpoints futuros. Domingo de manhã continua bloqueado."""
        if session_id == "sunday_morning":
            return False
        return messaging_unlock_session(session_id)
