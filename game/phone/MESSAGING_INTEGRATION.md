# Sistema de mensagens

`messaging_system.rpy` mantém dados, histórico, notificações, atividade, relógio narrativo e progresso salvo das sessões. `phone_screens.rpy` apresenta a lista e as conversas; `phone_navigation.rpy` controla a pilha de telas.

## Sessões narrativas

- Sexta-feira de manhã: `act_a_phone_intro` abre o tutorial de uma rodada. Ele não altera afinidade nem personalidade do protagonista.
- Primeira sexta-feira à noite: `act_a_night_messages` libera `friday_night`, com seis rodadas no grupo e definição da rota ao concluir.
- Primeiro sábado à noite: `act_a_demo_end` libera três rodadas privadas para a rota escolhida.
- Terça à noite: grupo e conversa privada da Nanami.
- Quinta à noite: grupo e conversa privada da Akari.
- Próxima sexta à noite: grupo e conversa privada da Rei.
- Próximo sábado à noite: conversa privada adicional da rota escolhida.
- Domingo de manhã: bloqueado; `messaging_schedule_hook("sunday_morning")` retorna `False`.

`PHONE_SESSION_WINDOWS` agrupa as sessões que pertencem a cada janela. Cada ID tem progresso, mensagens semeadas, pontuação e conclusão próprios em `messaging_session_state`. Fechar o celular não reinicia a rodada; a janela continua disponível até a história avançar ou todas as sessões da janela terminarem.

## Contatos e conversas

Akari e o grupo começam na lista; Mãe e Amigo são históricos somente leitura. Nanami e Rei só entram nos contatos se adicionadas pelo jogador. Uma mensagem espontânea cria histórico e item na lista mesmo antes de salvar o contato.

As sessões privadas usam o mesmo sistema de três escolhas do grupo, mas têm conteúdo e progresso próprios. Pontos privados vão somente para a personagem daquela conversa. Só as escolhas em grupo podem alterar afinidade das três; `protagonist_tone` não é tocado.

## Dados derivados

- `messaging_activity` registra uma sequência crescente por conversa; a lista ordena pela atividade mais recente, sem comparar horas como texto.
- `messaging_unread` guarda contagens individuais. `messaging_update_unread_total()` normaliza os valores e sincroniza `unread_messages`.
- `PHONE_SESSION_CLOCKS` define o horário fictício de início de cada sessão. Cada mensagem da sessão avança um minuto narrativo; não usa o relógio do computador.
- `messaging_migrate_state()` completa campos ausentes em saves antigos sem substituir o dicionário das sessões nem apagar progresso existente.

Quando uma nova janela for adicionada, registre seus IDs em `PHONE_SESSION_WINDOWS` e chame `messaging_schedule_hook()` no checkpoint narrativo correspondente.
