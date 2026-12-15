# Game design — Entre Linhas

## Conceito

Uma visual novel sobre quatro estudantes que se conhecem durante um trabalho em grupo. A primeira versão começa cotidiana e deixa o terror psicológico para os atos posteriores. Mudanças meta futuras devem acontecer apenas na ficção do próprio jogo; o projeto não acessa arquivos, sensores ou serviços externos.

## Atos

- **A — Normalidade:** introdução, apresentação do grupo, mensagens, escolha de aproximação e saída de sábado. Implementado em versão curta.
- **B — Inconsistências:** reservado para mensagens, imagens e ambientes que mudam. `story/act_b.rpy` mantém um label de extensão.
- **C — Desintegração:** reservado para repetição de passeios e deterioração gradual. `story/act_c.rpy` mantém um label de extensão.
- **D — Revelação:** reservado para manifestação explícita e interferências internas ao jogo. `story/act_d.rpy` mantém um label de extensão.

Origem e objetivo da entidade, destinos dos personagens, desfecho, número de finais e natureza da barreira ficcional permanecem indefinidos.

## Personagens e rotas

Os nomes de exibição provisórios ficam centralizados em `characters/characters.rpy`.

- **Protagonista:** estudante controlado pelo jogador; as escolhas definem o tom.
- **Garota loira:** tímida, desenha e carrega um caderno. Rota de confiança e tempo; biblioteca provisória.
- **Garota popular:** comunicativa, vaidosa e organizadora. Rota de atenção e admiração; loja de maquiagem provisória.
- **Garota gótica:** reservada, direta e ligada a jogos. Rota de afinidade e abertura; loja de videogames provisória.

`affection_blonde`, `affection_popular` e `affection_gothic` acompanham as escolhas. `route_choice` registra a aproximação principal sem remover as demais garotas da história.

## Sistemas implementados

- Menu principal, configurações de áudio/texto e menus nativos de salvar/carregar do Ren'Py.
- Fluxo linear do começo de sexta-feira até o fim do primeiro sábado.
- Escolhas com alteração de relacionamento e uma rota selecionável em cada partida.
- Celular por TAB ou botão de interface, com MSG, Galeria e Músicas.
- Histórico fictício de conversa em grupo e conversas privadas; respostas rápidas incrementam relacionamentos.
- Galeria com miniaturas e visualização individual.
- Biblioteca musical demonstrativa sem reprodução de áudio.
- Cenários e retratos substituíveis desenhados por formas como placeholders.
- Estado global do ato, dia, checkpoint, rota, relacionamentos e apps disponível para salvamentos Ren'Py.
- Catálogo de IDs dos 12 cenários planejados e da biblioteca adicional em `systems/scene_catalog.rpy`; `story_variant` seleciona futuras variantes internas por ato/rota.

## Provisório e próximas etapas

Nomes, identidade visual, cenários, fotos, faixas, tema do projeto e destinos são provisórios. O sistema de música apresenta estados de reprodução sem áudio. O celular e as cenas não têm ainda histórico persistente de mensagens além dos dados de demonstração.

Referência preservada para o Ato C, ainda sem implementação: no segundo passeio da rota popular, a pergunta “Estou bonita?” reaparece distorcida; caso o protagonista responda que sim, a resposta possível é “Então por que dói tanto?”.

Próximas etapas sugeridas: instalar o SDK Ren'Py e executar o lint, substituir placeholders por sprites e fundos, criar dias entre sábado e a apresentação, desenvolver conversas adicionais e então planejar as inconsistências dos atos B–D sem fechar elementos narrativos ainda em aberto.
