# 08 · Guia do My Doop (canvas HTML)

O My Doop é um canvas onde cada **frame** é um documento HTML/CSS renderizado (ex.: 1080x1350). Ferramentas via MCP:
`get_canvas`, `create_frame`, `get_frame`, `edit_frame_html`, `set_frame_html`, `get_frame_screenshot`,
`update_frame` (mover/renomear), `create_canvas_page`, `create_tokens`, `upload_asset`, `save_decision`.
Use sempre o mesmo `agent_name`.

## Organização
- Uma **página por coleção**; carrosséis numa linha (y=0) e o dia a dia em outra (ex.: y=1600), x de 1180 em 1180.
- Versões novas numa linha abaixo (y=3200...). Nada é apagado sem o designer pedir.
- Página "00 · Estudo" com os frames de direção e referências.

## Tokens
- Crie tokens de cor da marca (`--color-papel`, `--color-tinta`, `--color-alerta`, `--color-cinza`) e de fonte
  (`--font-display`, `--font-acento`, `--font-sistema`) e use `var(--...)` nos frames. O Doop avisa quando um hex
  repete um token.

## Fontes
- Google Fonts por `<link>` no `<head>` (fontes variáveis com eixo `wdth` funcionam).
- Fontes da **biblioteca do Doop** têm o `@font-face` injetado sozinho: use o nome exato em `font-family`
  (inclusive ™ e acentos) e não carregue de outro lugar. Teste num frame antes.

## Imagens
- `upload_asset` (arquivo local) devolve uma URL de upload; envie com `curl -T` e use a URL `/a/<id>.jpg` no frame.
- Processamento (halftone, recorte) é feito localmente e enviado pronto.

## Armadilhas
1. **O Doop reescreve o HTML salvo**: estilos voltam com espaços (`font-size: 150px;`), aspas viram `&quot;` e ele
   injeta um bloco `<style data-doop-fonts>`. `edit_frame_html` exige `old_str` **exato e único**: sempre
   `get_frame` antes e copie do HTML atual.
2. **Edições manuais do designer** aparecem como `data-doop-hidden="true"`, `display: none !important`, estilos
   alterados. Preserve.
3. Depois de `create_frame`/`edit`, **sempre** `get_frame_screenshot` e olhe a imagem.
4. **Exportar PNG**: `https://<host>/i/<frame>.png?scale=1&v=<versão>` (o `v` vem do `image_url` do `get_canvas`
   mais recente). Em lote, o servidor responde **429**: pausa de ~1,5s entre arquivos e retry com espera crescente.
5. `set_frame_html` substitui tudo: só use quando for reescrever o frame inteiro de propósito, preservando o que
   o designer mexeu.
6. Correções globais em muitos frames: divida por página entre agentes paralelos, cada um com a regra exata,
   "leia antes de editar", "screenshot depois" e "não crie nem mova frames".
