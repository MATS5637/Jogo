# Guia de recursos

O projeto inicia sem imagens ou áudio externos. Os cenários coloridos, cartões de personagens e miniaturas da galeria são placeholders construídos em `screens.rpy` e `phone/phone_screens.rpy`; portanto, não há caminho quebrado para um recurso ausente.

## Estrutura recomendada

Crie as pastas abaixo dentro de `game/` ao adicionar recursos:

```text
images/
  backgrounds/
  characters/
  gallery/
  ui/
audio/
  music/
  sfx/
```

## Cenários

IDs usados nas cenas: `classroom`, `hallway`, `store`, `library`, `shop`, `game_shop` e `courtyard`. Cenários planejados para expansão: banheiro geral, cabine de banheiro, exterior, galeria de arte, caminho comercial e auditório/sala de exposição.

Recomendação: fundos PNG ou WEBP em 1920×1080 (16:9). Faça variantes com sufixo explícito, por exemplo `classroom_normal.webp` e `classroom_alt.webp`, e selecione-as por um helper condicionado a `current_act`, rota e progresso. Biblioteca é um destino separado da galeria de arte.

## Personagens

Use sprites PNG com transparência, altura aproximada de 1200–1600 px, mantendo enquadramento e escala consistentes entre expressões. Nomeie por identificador e expressão: `blonde_shy.png`, `popular_smile.png`, `gothic_neutral.png`. Os IDs de personagem estão em `CAST` em `characters/characters.rpy` e os cartões provisórios em `screen cast_portraits`.

Character sheets não são sprites prontos: recorte e prepare as poses antes de usar. Para adicionar expressões, importe a imagem e declare um `image` Ren'Py com nome estável; substitua o cartão placeholder na tela de elenco ou use `show`/`hide` na camada de personagens.

## Galeria e interface

As quatro miniaturas demonstrativas estão na lista `GALLERY_ITEMS` em `phone/phone_system.rpy`. Troque os itens por caminhos de imagem e atualize `gallery_app` para renderizar `add`/`imagebutton`. Ícones podem ser PNG/SVG convertido, com canvas quadrado de 256×256 px.

## Áudio

Use OGG para música e efeitos; evite material comercial sem licença. Coloque trilhas em `audio/music/` e efeitos em `audio/sfx/`. Cadastre faixas em `PHONE_TRACKS` e defina a reprodução com canais do Ren'Py quando houver arquivos. O aplicativo atual é apenas demonstrativo.

## Substituição segura

Preserve os IDs lógicos de cenários, personagens e faixas; substitua o desenho no mesmo componente da interface. As imagens devem ficar dentro de `game/` e ser referenciadas por caminho relativo ao diretório `game`. Não use scripts que leiam ou alterem arquivos fora do próprio jogo.
