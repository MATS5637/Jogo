# Sistema de mensagens

O estado salvo e as funcoes do app MSG estao em messaging_system.rpy; phone_screens.rpy monta lista, historico, detalhes do grupo e escolhas. As conversas e sessoes ficam em PHONE_MESSAGE_SESSIONS.

## Progresso narrativo

- A primeira sexta de manha: act_a_phone_intro inicializa os contatos e mantem o tutorial de uma escolha sem afinidade.
- A primeira sexta a noite: act_a_night_messages libera friday_night; a rota e definida ao concluir as seis rodadas.
- O primeiro sabado a noite: act_a_demo_end libera saturday_night, uma conversa privada de tres rodadas.
- Terca, quinta, sexta seguinte e sabado seguinte: os dados estao preparados como tuesday_night, thursday_night, next_friday_night e next_saturday_night.

Quando os respectivos trechos de historia forem escritos, chame messaging_schedule_hook("tuesday_night") (ou o ID da sessao) no checkpoint noturno, antes de abrir phone. Cada sessao e unica e salva seu indice; ao terminar, o acesso fecha. Domingo de manha fica desativado por messaging_schedule_hook("sunday_morning").

## Regras

- Respostas do tutorial nao alteram afinidade.
- Os pontos da sessao de sexta sao independentes dos pontos acumulados antes. O empate considera a ultima resposta pontuada; se ainda persistir, usa Nanami, Akari e Rei nessa ordem.
- O convite privado pode aparecer como conversa recebida sem salvar o contato; o jogador pode adicionar Nanami ou Rei nos detalhes do grupo ou na conversa recebida.
- Mae e Amigo sao historicos somente de leitura. Numeros sao ficticios.
- protagonist_tone nao e alterado pelo minigame.
