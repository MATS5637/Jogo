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
default messaging_activity = {}
default messaging_activity_counter = 0
default messaging_active_window = None
default messaging_narrative_time = "09:17"
default messaging_pending_delivery = {}
default messaging_delivery_paused = False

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
        {"incoming": [("Akari", "Como está o material? Ainda dá tempo de ajustar com calma.")], "choices": [("Rascunho", "Posso revisar os desenhos com Nanami.", "Nanami: Isso ajudaria bastante.", (2,0,0)), ("Checklist", "Eu confiro o que falta na lista.", "Akari: Já estou abrindo a planilha.", (0,2,0)), ("Texto", "Vou reler a parte escrita.", "Rei: Revisão cuidadosa evita retrabalho.", (0,0,2))]},
        {"incoming": [("Rei", "Apresentar na frente da sala é uma ideia questionável.")], "choices": [("Apoio", "A gente pode dividir as falas.", "Nanami: Assim fica menos assustador.", (2,0,0)), ("Prática", "Podemos ensaiar uma vez juntos.", "Akari: Eu marco um horário.", (0,2,0)), ("Honesto", "Também fico nervoso. Vamos resolver no caminho.", "Rei: Resposta aceitável.", (0,0,2))]},
        {"incoming": [("Nanami", "Obrigada por ajudarem com o desenho.")], "choices": [("Cuidado", "Seu trabalho merece tempo e cuidado.", "Nanami: Fico feliz que você pense assim.", (2,0,0)), ("Equipe", "O grupo está funcionando bem.", "Akari: Eu sabia que a organização ajudaria.", (0,2,0)), ("Mérito", "Você fez a parte mais difícil.", "Rei: Reconhecer o trabalho dos outros. Bom.", (0,0,2))]}]},
    "next_friday_night": {"conversation": "group", "rounds": [
        {"incoming": [("Akari", "O material está quase pronto. Algum ajuste que ainda valha a pena fazer?")], "choices": [("Calma", "Vamos revisar sem tentar mudar tudo.", "Nanami: Isso me deixa mais tranquila.", (2,0,0)), ("Plano", "Confiro a ordem e os materiais.", "Akari: Já está quase tudo pronto.", (0,2,0)), ("Texto", "Leio a versão final mais uma vez.", "Rei: Melhor do que improvisar citações.", (0,0,2))]},
        {"incoming": [("Nanami", "Ainda estou nervosa com a apresentação.")], "choices": [("Apoio", "Você não precisa fazer isso sozinha.", "Nanami: Obrigada. Vou lembrar disso.", (2,0,0)), ("Confiança", "Seu material está muito bem preparado.", "Akari: E vamos estar todos lá.", (0,2,0)), ("Prática", "Podemos repassar sua parte uma vez.", "Rei: Ensaio curto. Sem drama.", (0,0,2))]},
        {"incoming": [("Rei", "Se alguém esquecer a fala, eu improviso. Talvez.")], "choices": [("Combinar", "A gente pode combinar um sinal para ajudar.", "Nanami: Isso seria bom.", (2,0,0)), ("Registrar", "Vou deixar a ordem das falas anotada.", "Akari: Enviei a versão final.", (0,2,0)), ("Improviso", "Se acontecer, a gente continua junto.", "Rei: Certo. Sem pânico coletivo.", (0,0,2))]}]},
    "next_saturday_night": {"conversation": "route", "rounds": [
        {"incoming": [("route", "O projeto está tomando forma. O que você gostaria de fazer agora?")], "choices": [("Caderno", "Quero ver o que você anda desenhando.", "Ela disse que pode mostrar um estudo novo.", (2,0,0)), ("Passeio", "Podemos escolher um lugar e tirar algumas fotos.", "Ela já começou a sugerir lugares.", (0,2,0)), ("Jogo", "Quero jogar alguma coisa com você.", "Ela respondeu com o nome de um jogo.", (0,0,2))]},
        {"incoming": [("route", "Foi estranho ver o projeto finalmente pronto.")], "choices": [("Orgulho", "Você pode se orgulhar do que fez.", "Ela agradeceu, mais aberta do que antes.", (2,0,0)), ("Memória", "Vou guardar as fotos desse dia.", "Ela gostou de ouvir isso.", (0,2,0)), ("Alívio", "Eu gostei de poder relaxar depois.", "Ela concordou sem pressa.", (0,0,2))]},
        {"incoming": [("route", "A gente continua se falando, certo?")], "choices": [("Sempre", "Quando quiser conversar, estou por aqui.", "Ela respondeu com um sorriso discreto.", (2,0,0)), ("Planos", "Sim. Ainda temos muitos planos pela frente.", "Ela mandou um emoji animado.", (0,2,0)), ("Sem pressa", "Sim. Sem pressa e sem obrigação.", "Ela apreciou a honestidade.", (0,0,2))]}]},
}

define PHONE_PRIVATE_SESSIONS = {
    "tuesday_private_blonde": {"conversation": "private", "target": "blonde", "rounds": [
        {"incoming": [("Nanami", "Terminei um rascunho pequeno. Ainda estou escolhendo as cores.")], "choices": [("Curiosidade", "Se quiser mostrar, vou gostar de ver.", "Nanami: Vou criar coragem e mandar.", (2,0,0)), ("Elogio", "Você sempre encontra combinações bonitas.", "Nanami: Obrigada... eu ainda estou aprendendo.", (1,0,0)), ("Sem pressa", "Pode guardar até ficar do jeito que você quer.", "Nanami: Gosto de não precisar decidir agora.", (2,0,0))]},
        {"incoming": [("Nanami", "Mandei. A parte azul ficou mais escura do que eu esperava.")], "choices": [("Detalhe", "Ela combina com o fim da tarde.", "Nanami: Era essa sensação que eu queria.", (2,0,0)), ("Pergunta", "Você costuma começar pelas cores?", "Nanami: Às vezes elas me ajudam a achar a ideia.", (1,0,0)), ("Apoio", "Ficou interessante. Dá para entender o clima.", "Nanami: Fico feliz que tenha passado isso.", (2,0,0))]},
        {"incoming": [("Nanami", "Obrigada por olhar. Eu quase apaguei antes de enviar.")], "choices": [("Acolher", "Ainda bem que você resolveu compartilhar.", "Nanami: Talvez eu mostre outros depois.", (2,0,0)), ("Leve", "Prometo não pedir uma exposição completa.", "Nanami: Ainda bem. Uma página por vez.", (1,0,0)), ("Recíproco", "Também fico inseguro com coisas que faço.", "Nanami: Então podemos trocar ideias sem pressa.", (2,0,0))]}]},
    "thursday_private_popular": {"conversation": "private", "target": "popular", "rounds": [
        {"incoming": [("Akari", "Separei as fotos do grupo. Essa aqui ficou ótima, né?")], "choices": [("Elogio", "Você sempre acha o melhor ângulo.", "Akari: Eu sabia que você ia notar.", (0,2,0)), ("Pergunta", "Como escolhe qual foto guardar?", "Akari: A que faz todo mundo parecer à vontade.", (0,2,0)), ("Cuidado", "Gostei porque todo mundo parece confortável.", "Akari: Esse é meu tipo favorito de foto.", (0,2,0))]},
        {"incoming": [("Akari", "Às vezes eu organizo tudo porque fico com medo de esquecer alguém.")], "choices": [("Entender", "Parece que você presta atenção em todo mundo.", "Akari: Tento. Nem sempre acerto de primeira.", (0,2,0)), ("Brincar", "Então vou confiar na sua lista oficial.", "Akari: Edição limitada, revisada por mim.", (0,1,0)), ("Agradecer", "É bom quando alguém toma essa iniciativa.", "Akari: Valeu. Eu gosto de fazer isso.", (0,2,0))]},
        {"incoming": [("Akari", "Pronto, agora escolhi a foto para guardar. Sem postar sem perguntar, claro.")], "choices": [("Respeito", "Boa regra. A lembrança também é de vocês.", "Akari: Exatamente. Você entende rápido.", (0,2,0)), ("Curiosidade", "Vai guardar no álbum do projeto?", "Akari: Sim, com uma legenda decente.", (0,2,0)), ("Descontraído", "Então fica como registro secreto da equipe.", "Akari: Segredo nada, só privacidade.", (0,1,0))]}]},
    "next_friday_private_gothic": {"conversation": "private", "target": "gothic", "rounds": [
        {"incoming": [("Rei", "Achei um jogo curto que dá para terminar num fim de semana.")], "choices": [("Interesse", "Que tipo de jogo?", "Rei: Mistério. Sem mapa que segura sua mão.", (0,0,2)), ("Desafio", "Manda o nome. Vou tentar sem guia.", "Rei: Certo. Depois não vale procurar solução.", (0,0,2)), ("Brincar", "Se eu travar, vou culpar o controle.", "Rei: Uma desculpa clássica. Aceitável.", (0,0,1))]},
        {"incoming": [("Rei", "O melhor é quando o jogo deixa você descobrir as regras sozinho.")], "choices": [("Concordar", "Gosto quando descobrir faz parte da diversão.", "Rei: Então talvez você sobreviva ao primeiro nível.", (0,0,2)), ("Perguntar", "Você costuma jogar para relaxar?", "Rei: Quando ninguém transforma isso em competição.", (0,0,2)), ("Provocar", "Vou tentar e depois peço uma dica só.", "Rei: Uma. Não prometo que vai ser útil.", (0,0,1))]},
        {"incoming": [("Rei", "Se jogar, me conta se passou da primeira fase.")], "choices": [("Combinar", "Conto. Sem esconder se eu perder.", "Rei: Finalmente, uma conversa honesta.", (0,0,2)), ("Humor", "Só se você admitir que estava torcendo.", "Rei: Não inventa coisas. Talvez.", (0,0,2)), ("Direto", "Pode deixar. Vou prestar atenção nos detalhes.", "Rei: Boa sorte. Você vai precisar.", (0,0,1))]}]},
}

define PHONE_SESSION_WINDOWS = {
    "friday_night": ("friday_night",),
    "saturday_night": ("saturday_night",),
    "tuesday_night": ("tuesday_night", "tuesday_private_blonde"),
    "thursday_night": ("thursday_night", "thursday_private_popular"),
    "next_friday_night": ("next_friday_night", "next_friday_private_gothic"),
    "next_saturday_night": ("next_saturday_night",),
}

define PHONE_SESSION_CLOCKS = {
    "tutorial": "09:40", "friday_night": "21:08", "saturday_night": "21:08",
    "tuesday_night": "21:12", "tuesday_private_blonde": "21:20",
    "thursday_night": "20:46", "thursday_private_popular": "20:54",
    "next_friday_night": "21:16", "next_friday_private_gothic": "21:24",
    "next_saturday_night": "21:08",
}

define PHONE_ROUTE_PRIVATE_ROUNDS = {
    "saturday_night": {
        "blonde": [
            {"incoming": [("route", "Obrigada por hoje. Fiquei pensando no meu caderno no caminho de volta.")], "choices": [("Desenho", "Quero ver quando você se sentir à vontade.", "Nanami: Talvez eu mande uma página amanhã.", (2,0,0)), ("Atenção", "Gostei de ouvir você falar do que gosta.", "Nanami: Eu também gostei de conversar.", (1,0,0)), ("Sem pressa", "Não precisa decidir agora.", "Nanami: Obrigada por entender.", (2,0,0))]},
            {"incoming": [("route", "Eu costumo guardar os desenhos que ainda não terminei.")], "choices": [("Curiosidade", "Você volta neles quando aparece uma ideia nova?", "Nanami: Sim. Às vezes eles mudam junto comigo.", (2,0,0)), ("Compartilhar", "Também tenho coisas que prefiro terminar no meu tempo.", "Nanami: É bom não precisar correr.", (1,0,0)), ("Incentivo", "Espero que um dia você me mostre um deles.", "Nanami: Acho que consigo fazer isso.", (2,0,0))]},
            {"incoming": [("route", "Foi bom hoje. Acho que consigo falar um pouco mais da próxima vez.")], "choices": [("Acolher", "Quando quiser. Eu vou ouvir.", "Nanami: Então vou guardar essa ideia.", (2,0,0)), ("Leve", "Combinado. Uma página por vez.", "Nanami: Uma página por vez.", (1,0,0)), ("Recíproco", "Também gostei de ficar com você.", "Nanami: ...Eu também.", (2,0,0))]}],
        "popular": [
            {"incoming": [("route", "Gostei da nossa ida à papelaria. Encontrei mais coisa do que estava na lista.")], "choices": [("Brincar", "A lista nunca teve chance contra você.", "Akari: Eu tinha uma lista reserva também.", (0,2,0)), ("Elogiar", "Você deixa até uma compra rápida divertida.", "Akari: Isso foi um elogio? Vou aceitar.", (0,2,0)), ("Perguntar", "O que você mais gostou de escolher?", "Akari: As canetas. As cores eram lindas.", (0,1,0))]},
            {"incoming": [("route", "Separei uma foto de hoje. Ficou boa, mas não vou postar sem perguntar.")], "choices": [("Respeito", "Obrigado por perguntar. Pode guardar para você.", "Akari: Pode deixar. Essa vai para meu álbum pessoal.", (0,2,0)), ("Curiosidade", "Qual parte da foto você mais gostou?", "Akari: Todo mundo parecia bem à vontade.", (0,2,0)), ("Humor", "A lista de compras também saiu na foto?", "Akari: Só a versão sem rabiscos.", (0,1,0))]},
            {"incoming": [("route", "Foi legal passar esse tempo juntos. A gente podia repetir sem transformar em evento oficial.")], "choices": [("Aceitar", "Eu gostaria. Sem agenda compartilhada desta vez.", "Akari: Não prometo não fazer uma mini lista.", (0,2,0)), ("Elogiar", "Você consegue deixar os planos leves.", "Akari: Tento não organizar até a diversão.", (0,2,0)), ("Provocar", "Só aceito se a lista tiver no máximo três itens.", "Akari: Vou negociar esse limite.", (0,1,0))]}],
        "gothic": [
            {"incoming": [("route", "A loja tinha um jogo usado que eu queria conferir. Não foi uma desculpa ruim para sair.")], "choices": [("Jogo", "Você chegou a encontrar algo interessante?", "Rei: Um jogo curto. Talvez eu te empreste.", (0,0,2)), ("Brincar", "Vou fingir que acredito que foi só pelo jogo.", "Rei: Faça isso. Fica mais simples.", (0,0,2)), ("Direto", "Eu gostei de ir com você.", "Rei: ...Também não foi ruim.", (0,0,1))]},
            {"incoming": [("route", "Tem um modo cooperativo naquele jogo. Dá para jogar sem falar o tempo todo.")], "choices": [("Aceitar", "Parece o tipo de conversa que funciona para nós.", "Rei: Não discordo.", (0,0,2)), ("Perguntar", "Você costuma jogar com outras pessoas?", "Rei: Poucas. É mais fácil combinar assim.", (0,0,2)), ("Provocar", "Então posso escolher o personagem mais forte?", "Rei: Pode tentar. Não prometo deixar.", (0,0,1))]},
            {"incoming": [("route", "Foi bom sair um pouco. Não precisa fazer disso uma grande coisa.")], "choices": [("Sincero", "Tudo bem. Eu gostei mesmo assim.", "Rei: Certo. Eu também gostei.", (0,0,2)), ("Humor", "Vou registrar como um elogio raro.", "Rei: Não registra nada.", (0,0,1)), ("Sem pressão", "A gente pode repetir sem planejar muito.", "Rei: Essa parte parece razoável.", (0,0,2))]}],
    },
    "next_saturday_night": {
        "blonde": [
            {"incoming": [("route", "Tenho desenhado alguns lugares que vimos. Ainda são só estudos.")], "choices": [("Interesse", "Quero ver quando você quiser mostrar.", "Nanami: Acho que agora consigo.", (2,0,0)), ("Perguntar", "Qual lugar foi mais difícil de desenhar?", "Nanami: A janela. A luz mudava muito.", (1,0,0)), ("Apoiar", "Estudos também podem guardar uma lembrança.", "Nanami: Nunca tinha pensado assim.", (2,0,0))]},
            {"incoming": [("route", "Fiquei feliz de ter compartilhado. Normalmente deixo essas páginas fechadas.")], "choices": [("Agradecer", "Obrigado por confiar em mim.", "Nanami: Obrigada por olhar com cuidado.", (2,0,0)), ("Recíproco", "Também gosto de dividir coisas no meu tempo.", "Nanami: Então estamos entendidos.", (1,0,0)), ("Leve", "Prometo não pedir uma galeria inteira.", "Nanami: Ainda bem.", (2,0,0))]},
            {"incoming": [("route", "Da próxima vez posso trazer meu caderno desde o começo.")], "choices": [("Animar", "Vou gostar de ver o que você estiver fazendo.", "Nanami: Então está combinado.", (2,0,0)), ("Acolher", "Só se você continuar confortável.", "Nanami: Vou lembrar disso.", (2,0,0)), ("Planos", "Podemos procurar outro lugar para desenhar.", "Nanami: Eu gostaria.", (1,0,0))]}],
        "popular": [
            {"incoming": [("route", "Organizei as fotos do projeto. Tem umas que me fazem rir toda vez.")], "choices": [("Perguntar", "Qual delas virou sua favorita?", "Akari: A que ninguém estava posando.", (0,2,0)), ("Elogiar", "Você sabe guardar o clima de um momento.", "Akari: Eu tento reparar nessas coisas.", (0,2,0)), ("Brincar", "Espero que não seja a foto em que eu pisquei.", "Akari: Não vou confirmar nem negar.", (0,1,0))]},
            {"incoming": [("route", "Gosto de registrar as coisas, mas também gosto de aproveitar sem olhar a tela.")], "choices": [("Concordar", "A melhor lembrança nem sempre vira foto.", "Akari: Exatamente. Essa eu vou guardar sem câmera.", (0,2,0)), ("Perguntar", "É difícil escolher quando fotografar?", "Akari: Às vezes. Estou aprendendo a esperar.", (0,2,0)), ("Humor", "Então hoje eu fico responsável por não deixar você fotografar tudo.", "Akari: Boa sorte com essa missão.", (0,1,0))]},
            {"incoming": [("route", "Obrigada por me acompanhar e não transformar tudo em pose.")], "choices": [("Sincero", "Eu gosto de estar com você, com ou sem foto.", "Akari: ...Vou guardar essa resposta.", (0,2,0)), ("Leve", "Mas uma foto espontânea ainda está liberada?", "Akari: Se perguntar antes, talvez.", (0,1,0)), ("Aceitar", "Da próxima vez escolhemos juntos o que registrar.", "Akari: Fechado.", (0,2,0))]}],
        "gothic": [
            {"incoming": [("route", "Terminei aquele jogo. O final não era tão óbvio quanto parecia.")], "choices": [("Curioso", "Qual pista você percebeu primeiro?", "Rei: Uma que quase todo mundo ignora.", (0,0,2)), ("Desafio", "Vou tentar descobrir sem você contar.", "Rei: Finalmente, alguém que aceita jogar direito.", (0,0,2)), ("Brincar", "Se eu errar, culpo a iluminação.", "Rei: A tela estava bem iluminada.", (0,0,1))]},
            {"incoming": [("route", "É divertido quando alguém acompanha sem pedir explicação de cada detalhe.")], "choices": [("Concordar", "Posso só jogar ao seu lado também.", "Rei: Isso funciona.", (0,0,2)), ("Perguntar", "Então prefere jogar em silêncio?", "Rei: Prefiro não precisar preencher cada pausa.", (0,0,2)), ("Sincero", "Gosto do seu jeito direto.", "Rei: Não se acostuma.", (0,0,1))]},
            {"incoming": [("route", "Podemos escolher outro jogo qualquer dia. Sem pressa para combinar.")], "choices": [("Aceitar", "Eu gostaria. Você escolhe o próximo.", "Rei: Vou escolher algo difícil.", (0,0,2)), ("Brincar", "Só não vale escolher algo impossível.", "Rei: Não prometo nada.", (0,0,1)), ("Recíproco", "Sem pressa combina comigo.", "Rei: Então está combinado.", (0,0,2))]}],
    },
}

init python:
    def _messaging_extra_rounds(kind, target=None):
        if target == "blonde":
            name, scores = "Nanami", ((2,0,0), (1,0,0), (2,0,0))
        elif target == "popular":
            name, scores = "Akari", ((0,2,0), (0,1,0), (0,2,0))
        elif target == "gothic":
            name, scores = "Rei", ((0,0,2), (0,0,1), (0,0,2))
        else:
            name, scores = "Akari", ((1,1,0), (0,1,1), (1,0,1))
        incoming = "Ainda estou pensando no que falta para o projeto. O que você acha?"
        if kind == "private":
            incoming = "Posso te perguntar uma coisa? Como você costuma organizar as ideias?"
        rounds = []
        for prompt, labels, messages, replies in (
            (incoming,
             ("Rascunho", "Conversa", "Pausa"),
             ("Podemos anotar as ideias e escolher com calma.", "Prefiro ouvir o que cada pessoa pensou.", "Não precisamos resolver tudo nesta noite."),
             ("Boa ideia. Assim ninguém precisa decidir correndo.", "Gosto de poder explicar meu lado também.", "É bom lembrar que ainda temos tempo.")),
            ("Obrigada por conversar comigo. Tem algo que você gostaria de acrescentar?",
             ("Apoio", "Detalhe", "Depois"),
             ("Pode contar comigo para revisar o que faltar.", "Quero guardar essa conversa como parte do dia.", "A gente pode continuar quando for melhor."),
             ("Obrigada. Saber disso já ajuda.", "Foi um dia que vale a pena lembrar.", "Combinado. Sem pressa."))):
            rounds.append({"incoming": [(name if kind != "route" else "route", prompt)],
                "choices": [(labels[i], messages[i], "%s: %s" % (name, replies[i]), scores[i]) for i in range(3)]})
        return rounds

    for _session_id, _data in PHONE_MESSAGE_SESSIONS.items():
        if _session_id not in ("friday_night", "saturday_night", "next_saturday_night"):
            _data["rounds"].extend(_messaging_extra_rounds(_data.get("conversation")))
    for _session_id, _data in PHONE_PRIVATE_SESSIONS.items():
        _data["rounds"].extend(_messaging_extra_rounds("private", _data.get("target")))
    for _session_id, _routes in PHONE_ROUTE_PRIVATE_ROUNDS.items():
        for _route, _rounds in _routes.items():
            _rounds.extend(_messaging_extra_rounds("route", _route))
    for _session_id in ("saturday_night", "next_saturday_night"):
        PHONE_MESSAGE_SESSIONS[_session_id]["rounds"].extend(_messaging_extra_rounds("route"))
    for _session in list(PHONE_MESSAGE_SESSIONS.values()) + list(PHONE_PRIVATE_SESSIONS.values()):
        for _round in _session.get("rounds", []):
            _round["choices"] = [(str(choice[0]).split()[0],) + tuple(choice[1:]) for choice in _round["choices"]]
    for _routes in PHONE_ROUTE_PRIVATE_ROUNDS.values():
        for _rounds in _routes.values():
            for _round in _rounds:
                _round["choices"] = [(str(choice[0]).split()[0],) + tuple(choice[1:]) for choice in _round["choices"]]

    def messaging_session_data(session_id):
        if session_id in PHONE_PRIVATE_SESSIONS:
            return PHONE_PRIVATE_SESSIONS[session_id]
        if session_id == "tutorial" and session_id not in PHONE_MESSAGE_SESSIONS:
            PHONE_MESSAGE_SESSIONS["tutorial"] = {"conversation": "group", "rounds": [{
                "incoming": [("Akari", "Em algumas conversas, você escolhe uma palavra. Isso influencia como cada garota vê você.")],
                "choices": [(x[0], x[1], x[2], (0, 0, 0)) for x in PHONE_TUTORIAL_CHOICES]}]}
        return PHONE_MESSAGE_SESSIONS.get(session_id)

    def messaging_empty_session_state():
        return {"round": 0, "seeded": [], "complete": False,
                "score": {"blonde": 0, "popular": 0, "gothic": 0}, "minute_offset": 0}

    def messaging_typing_delay(message):
        return round(min(3.0, max(0.8, 0.8 + len(str(message)) / 45.0)), 2)

    def messaging_migrate_state():
        global messaging_contacts, messaging_history, messaging_unread
        global messaging_activity, messaging_activity_counter
        global messaging_pending_delivery
        messaging_contacts = messaging_contacts or ["popular", "group", "mother", "friend"]
        messaging_history = messaging_history or {}
        messaging_unread = messaging_unread or {}
        messaging_activity = messaging_activity or {}
        messaging_pending_delivery = messaging_pending_delivery or {}
        # Saves from older builds stored at most one reply per session.
        for session_id, pending in list(messaging_pending_delivery.items()):
            if isinstance(pending, dict) and "messages" not in pending:
                message = {"sender": pending.get("responder", ""), "text": pending.get("reply", "")}
                messaging_pending_delivery[session_id] = {
                    "conversation": pending.get("conversation"), "messages": [message],
                    "current": None, "phase": "reply", "remaining": float(pending.get("remaining", pending.get("delay", 1.0))),
                }
        messaging_activity_counter = max([int(messaging_activity_counter)] + [int(value) for value in messaging_activity.values()])
        for conversation in messaging_history:
            messaging_unread[conversation] = max(0, int(messaging_unread.get(conversation, 0)))
            if conversation not in messaging_activity:
                messaging_activity_counter += 1
                messaging_activity[conversation] = messaging_activity_counter
        for session_id, state in messaging_session_state.items():
            state.setdefault("score", {"blonde": 0, "popular": 0, "gothic": 0})
            for key in ("blonde", "popular", "gothic"):
                state["score"].setdefault(key, 0)
                state["score"][key] = int(state["score"][key])
            state.setdefault("seeded", [])
            state.setdefault("round", 0)
            state.setdefault("complete", False)
            state.setdefault("minute_offset", 0)
        messaging_update_unread_total()

    def messaging_initialize():
        global messaging_initialized, messaging_contacts, messaging_history, messaging_unread
        global messaging_activity, messaging_activity_counter
        if messaging_initialized:
            messaging_migrate_state()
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
        messaging_activity = {"mother": 1, "friend": 2, "popular": 3, "group": 4}
        messaging_activity_counter = 4
        messaging_initialized = True
        messaging_migrate_state()

    def messaging_update_unread_total():
        global unread_messages, messaging_unread
        messaging_unread = {key: max(0, int(value)) for key, value in messaging_unread.items()}
        unread_messages = sum(messaging_unread.values())

    def messaging_is_open(conversation):
        return (getattr(renpy.store, "phone_opened", False)
                and getattr(renpy.store, "phone_nav", ["home"])[-1:] == ["chat"]
                and getattr(renpy.store, "phone_chat_atual", None) == conversation)

    def messaging_clock_time(session_id=None, advance=False):
        session_id = session_id or messaging_active_session
        state = messaging_session_state.get(session_id, {}) if session_id else {}
        start = PHONE_SESSION_CLOCKS.get(session_id, getattr(renpy.store, "messaging_narrative_time", "09:40"))
        hour, minute = [int(part) for part in start.split(":")]
        total = hour * 60 + minute + int(state.get("minute_offset", 0))
        result = "%02d:%02d" % ((total // 60) % 24, total % 60)
        if advance and session_id:
            state["minute_offset"] = int(state.get("minute_offset", 0)) + 1
        return result

    def messaging_status_time():
        return getattr(renpy.store, "messaging_narrative_time", "09:40")

    def messaging_append(conversation, sender, message, own=False, time=None, session_id=None):
        global messaging_activity_counter, messaging_activity, messaging_narrative_time
        messaging_initialize()
        time = time or messaging_clock_time(session_id, advance=bool(session_id or messaging_active_session))
        item = {"sender": sender, "text": message, "time": time, "own": own,
                "day": getattr(renpy.store, "story_day", "sexta-feira")}
        messaging_narrative_time = time
        messaging_history.setdefault(conversation, []).append(item)
        messaging_activity_counter += 1
        messaging_activity[conversation] = messaging_activity_counter
        if not own and not messaging_is_open(conversation):
            messaging_unread[conversation] = messaging_unread.get(conversation, 0) + 1
        messaging_update_unread_total()
        return item

    def messaging_sorted_conversations():
        messaging_initialize()
        conversations = list(dict.fromkeys(messaging_contacts + list(messaging_history.keys())))
        order = {key: index for index, key in enumerate(("group", "popular", "blonde", "gothic", "mother", "friend"))}
        return sorted(conversations, key=lambda key: (-messaging_activity.get(key, 0), order.get(key, 99), key))

    def messaging_preview(conversation, limit=22):
        history = messaging_history.get(conversation, [])
        if not history:
            return "Nova conversa"
        item = history[-1]
        message = msg_clean_text(item["sender"], item["text"]) if "msg_clean_text" in globals() else item["text"]
        message = " ".join(message.split())
        return message if len(message) <= limit else message[:max(1, limit - 1)].rstrip() + "…"

    def messaging_session_conversation(session_id):
        data = messaging_session_data(session_id) or {}
        kind = data.get("conversation")
        if kind == "route":
            return route_choice or "popular"
        if kind == "private":
            return data.get("target")
        return kind

    def messaging_session_rounds(session_id):
        data = messaging_session_data(session_id) or {}
        if session_id in ("saturday_night", "next_saturday_night"):
            target = route_choice or "popular"
            return PHONE_ROUTE_PRIVATE_ROUNDS[session_id][target]
        return data.get("rounds", [])

    def messaging_session_for_conversation(conversation):
        messaging_initialize()
        for session_id in messaging_unlocked_sessions:
            data = messaging_session_data(session_id)
            state = messaging_session_state.get(session_id, {})
            if data and not state.get("complete", False) and messaging_session_conversation(session_id) == conversation:
                return session_id
        return None

    def messaging_window_complete(window_id):
        session_ids = PHONE_SESSION_WINDOWS.get(window_id, (window_id,))
        return bool(session_ids) and all(messaging_session_state.get(key, {}).get("complete", False) for key in session_ids)

    def messaging_unlock_session(session_id):
        global messaging_unlocked_sessions, messaging_active_session, messaging_session_state, phone_available, phone_used_today, messaging_narrative_time
        if messaging_session_data(session_id) is None:
            return False
        state = messaging_session_state.get(session_id)
        if state and state.get("complete", False):
            return False
        if session_id not in messaging_unlocked_sessions:
            messaging_unlocked_sessions.append(session_id)
        messaging_session_state.setdefault(session_id, messaging_empty_session_state())
        messaging_narrative_time = PHONE_SESSION_CLOCKS.get(session_id, messaging_narrative_time)
        if not messaging_active_session or messaging_session_state.get(messaging_active_session, {}).get("complete", False):
            messaging_active_session = session_id
        phone_available = True
        phone_used_today = False
        messaging_seed_current_round(messaging_active_session)
        return True

    def messaging_current_round(session_id=None):
        session_id = session_id or messaging_active_session
        data = messaging_session_data(session_id) if session_id else None
        if not data:
            return None
        state = messaging_session_state.setdefault(session_id, messaging_empty_session_state())
        rounds = messaging_session_rounds(session_id)
        index = int(state.get("round", 0))
        if state.get("complete", False) or index >= len(rounds):
            return None
        return rounds[index]

    def messaging_seed_current_round(session_id=None):
        session_id = session_id or messaging_active_session
        if not session_id or session_id in messaging_pending_delivery:
            return
        current = messaging_current_round(session_id)
        if current is None:
            return
        state = messaging_session_state[session_id]
        index = state["round"]
        key = "%s:%d" % (session_id, index)
        if key not in state["seeded"]:
            conversation = messaging_session_conversation(session_id)
            messages = []
            for sender, message in current["incoming"]:
                if sender == "route":
                    sender = PHONE_CONTACT_INFO.get(route_choice, PHONE_CONTACT_INFO["popular"])["name"]
                messages.append({"sender": sender, "text": message})
            state["seeded"].append(key)
            if messages:
                messaging_pending_delivery[session_id] = {
                    "conversation": conversation, "messages": messages, "current": None,
                    "phase": "incoming", "remaining": 0.0,
                }

    def messaging_submit_choice(option_index, session_id=None):
        global messaging_active_session, messaging_tutorial_done, route_choice, phone_available, phone_used_today
        session_id = session_id or messaging_active_session
        if messaging_pending_delivery:
            return False
        current = messaging_current_round(session_id)
        if current is None or option_index not in (0, 1, 2):
            return
        state = messaging_session_state[session_id]
        data = messaging_session_data(session_id)
        _, sent, reply, scores = current["choices"][option_index]
        conversation = messaging_session_conversation(session_id)
        messaging_append(conversation, protagonist_name, sent, True, session_id=session_id)
        if session_id == "tutorial":
            responder = ("Nanami", "Akari", "Rei")[option_index]
        elif data.get("conversation") == "route":
            responder = PHONE_CONTACT_INFO[conversation]["name"]
        elif data.get("conversation") == "private":
            responder = PHONE_CONTACT_INFO[data["target"]]["name"]
        else:
            responder = ("Nanami", "Akari", "Rei")[max(range(3), key=lambda i: scores[i])]
        replies = [reply] if isinstance(reply, str) else reply
        reply_messages = []
        for reply_item in replies:
            if (isinstance(reply_item, tuple) or type(reply_item) is type([])) and len(reply_item) == 2:
                reply_sender, reply_text = reply_item
            else:
                original_text = str(reply_item)
                reply_sender, separator, parsed_text = original_text.partition(": ")
                if not separator or not parsed_text:
                    reply_sender = responder
                reply_text = original_text
            reply_messages.append({"sender": reply_sender or responder, "text": reply_text})
        delay = messaging_typing_delay(reply_messages[0]["text"]) if reply_messages else 0.0
        messaging_pending_delivery[session_id] = {
            "conversation": conversation,
            "messages": reply_messages,
            "current": None, "phase": "reply", "remaining": delay,
        }

        if data.get("conversation") == "group":
            for route, amount in zip(("blonde", "popular", "gothic"), scores):
                add_affection(route, amount)
        elif data.get("conversation") == "route":
            add_affection(conversation, scores[("blonde", "popular", "gothic").index(conversation)])
        elif data.get("conversation") == "private":
            target = data["target"]
            add_affection(target, scores[("blonde", "popular", "gothic").index(target)])
        for i, route in enumerate(("blonde", "popular", "gothic")):
            state["score"][route] += scores[i]
        state["last_choice"] = option_index
        return True

    def messaging_tick_pending(session_id=None):
        if not messaging_pending_delivery:
            return
        session_id = session_id or next(iter(messaging_pending_delivery))
        pending = messaging_pending_delivery[session_id]
        if pending.get("current") is None:
            if not pending["messages"]:
                return messaging_deliver_pending(session_id)
            pending["current"] = pending["messages"].pop(0)
            pending["remaining"] = messaging_typing_delay(pending["current"]["text"])
            return
        pending["remaining"] = max(0.0, float(pending.get("remaining", 1.0)) - 0.1)
        if pending["remaining"] <= 0:
            return messaging_deliver_pending(session_id)

    def messaging_deliver_pending(session_id=None):
        global messaging_active_session, messaging_tutorial_done, phone_available, phone_used_today
        if not messaging_pending_delivery:
            return False
        session_id = session_id or next(iter(messaging_pending_delivery))
        pending = messaging_pending_delivery.get(session_id)
        if not pending:
            return False
        current_message = pending.get("current")
        if current_message:
            messaging_append(pending["conversation"], current_message["sender"], current_message["text"], session_id=session_id)
            pending["current"] = None
        if pending.get("messages"):
            pending["remaining"] = 0.0
            return True
        messaging_pending_delivery.pop(session_id, None)
        state = messaging_session_state[session_id]
        if pending.get("phase") == "reply":
            state["round"] += 1
            if state["round"] >= len(messaging_session_rounds(session_id)):
                state["complete"] = True
                if session_id == "tutorial":
                    messaging_tutorial_done = True
                elif session_id == "friday_night":
                    messaging_finish_friday()
                if messaging_active_session == session_id:
                    messaging_active_session = None
                if messaging_active_window and messaging_window_complete(messaging_active_window):
                    phone_available = False
                    phone_used_today = True
            else:
                messaging_seed_current_round(session_id)
        return True

    def messaging_finish_friday():
        global route_choice, messaging_last_tie_break, messaging_active_session
        state = messaging_session_state["friday_night"]
        if state.get("finish_applied", False):
            return route_choice
        scores = state["score"]
        high = max(scores.values())
        tied = [key for key in ("blonde", "popular", "gothic") if scores[key] == high]
        recent = messaging_session_rounds("friday_night")[-1]["choices"]
        last_scores = recent[state.get("last_choice", 0)][3]
        recent_high = max(last_scores)
        recent_routes = [key for i, key in enumerate(("blonde", "popular", "gothic")) if last_scores[i] == recent_high and recent_high > 0]
        winner = next((key for key in recent_routes if key in tied), tied[0])
        messaging_last_tie_break = "Maior pontuação total; empate pela última resposta; persistindo, Nanami > Akari > Rei."
        route_choice = winner
        set_main_route(winner)
        state["complete"] = True
        state["finish_applied"] = True
        invites = {
            "blonde": "Se você quiser, amanhã podemos procurar referências juntos.",
            "popular": "Amanhã vou passar na papelaria. Quer vir comigo?",
            "gothic": "A loja de jogos fica aberta amanhã. Se quiser, pode ir junto."}
        messaging_append(winner, PHONE_CONTACT_INFO[winner]["name"], invites[winner], session_id="friday_night")
        messaging_active_session = None
        return winner

    def messaging_select_conversation(conversation):
        global messaging_selected_conversation, messaging_active_session
        messaging_initialize()
        messaging_selected_conversation = conversation
        messaging_unread[conversation] = 0
        messaging_update_unread_total()
        messaging_active_session = messaging_session_for_conversation(conversation)
        if messaging_active_session:
            messaging_seed_current_round(messaging_active_session)

    def messaging_begin_tutorial():
        global messaging_active_session, messaging_unlocked_sessions
        if messaging_tutorial_done or messaging_active_session:
            return
        messaging_session_data("tutorial")
        messaging_session_state.setdefault("tutorial", messaging_empty_session_state())
        if "tutorial" not in messaging_unlocked_sessions:
            messaging_unlocked_sessions.append("tutorial")
        messaging_active_session = "tutorial"
        messaging_seed_current_round("tutorial")

    def messaging_schedule_hook(session_id):
        """Desbloqueia a janela narrativa do dia. Domingo permanece bloqueado."""
        global messaging_active_window, messaging_active_session, phone_available, phone_used_today
        if session_id == "sunday_morning" or session_id not in PHONE_SESSION_WINDOWS:
            phone_available = False
            return False
        messaging_initialize()
        messaging_active_window = session_id
        session_ids = PHONE_SESSION_WINDOWS[session_id]
        unlocked = False
        for item in session_ids:
            unlocked = messaging_unlock_session(item) or unlocked
            messaging_seed_current_round(item)
        pending = [item for item in session_ids if not messaging_session_state.get(item, {}).get("complete", False)]
        if pending:
            phone_available = True
            phone_used_today = False
            if not messaging_active_session or messaging_session_state.get(messaging_active_session, {}).get("complete", False):
                messaging_active_session = pending[0]
            messaging_seed_current_round(messaging_active_session)
        else:
            phone_available = False
            phone_used_today = True
        return unlocked
    def messaging_add_contact(contact):
        global messaging_contacts, messaging_added_contacts
        messaging_initialize()
        if contact not in PHONE_CONTACT_INFO or contact in ("mother", "friend", "group"):
            return False
        if contact not in messaging_contacts:
            messaging_contacts.append(contact)
        if contact not in messaging_added_contacts:
            messaging_added_contacts.append(contact)
