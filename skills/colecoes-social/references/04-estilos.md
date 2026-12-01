# 04 · Catálogo de estilos de edição

Cada coleção ganha **um** estilo. As receitas usam tokens (`papel`, `tinta`, `acento`, `neutro`, `noite`) para servir
a qualquer marca. Valores em px no canvas 1080x1350.

## Clínica (limpo, confiável)
- Papel com grade fina de 54px quase invisível; foto em cartão arredondado (~36px de raio).
- Pílulas de categoria em mono pequeno; check na cor tinta; **só um** elemento no acento.
- Margem 81. Títulos em grotesca, peso alto, sentence case.
- Bom para: educação, passo a passo, institucional.

## Brutalista (tipografia como estrutura)
- Moldura de ~6px com células (grid visível), mono em caixa alta para rótulos.
- Grotesca **larga** (wdth 112–125 se a fonte for variável) em tamanhos enormes, com quebra hifenizada
  proposital ("Levan-/te").
- Foto P&B lavada com a cor tinta (multiply). Réguas, números de série.
- Bom para: hábitos, frases-comando, séries.

## Jornal / revista (editorial, lido até o fim)
- Papel jornal levemente amarelado (ex.: `#EFEBE2`) com grão; nome do "jornal" em serifa display; fio duplo.
- Capitular, colunas, legenda de foto em mono, "leia também", citação em bloco, cupom recortável.
- Foto P&B com leve sépia. **Margem 60**, rodapé com linha na mesma altura em todas as artes.
- **Não justificar** coluna estreita (abre buracos entre palavras); uma coluna alinhada à esquerda é melhor.
- Bom para: notícia, entrevista, serviço, carrossel em capítulos.

## Halftone (impresso, gráfico)
- Foto em retícula de duas cores da marca (`scripts/halftone.py`: trama ~7px a 45°, gama ~0,7).
- Título em display pesada (caixa alta se a fonte só tiver maiúsculas); opcional sombra deslocada no acento
  (efeito de impressão fora de registro) – teste com o designer, pode ser removida.
- Pontos como textura de fundo e como marcadores.
- **Nunca** halftone em rosto/pele de paciente em close. Use em objeto, anatomia, cena aberta.
- Bom para: anatomia, diagramas, conteúdo salvável.

## Comercial (converter sem cara de anúncio genérico)
- Foto colorida **na arte inteira** com esfumado na cor do fundo pelo lado do texto (cena aberta), **ou** foto em
  bloco (coluna/faixa) quando a foto é de detalhe.
- Título em **duas vozes** da mesma família: 300 na primeira parte, 800 na conclusão.
- Selo "ticket" em mono (recortes laterais com `mask: radial-gradient`) como assinatura; ponto no acento.
- Listas em **linhas finas** com número em mono, sem cartões com ícone.
- Rodapé único: linha fina, logo, CTA em texto com seta ("Agende pelo link da bio").
- Evitar: pílulas, sombras, cantos arredondados, botões falsos, selo grande no acento.

## Outros candidatos (ainda não testados em produção)
- **Colagem**: 3 planos, recortes com sombra curta, fita adesiva, papel rasgado.
- **Risografia**: duas tintas sobrepostas em multiply, registro levemente deslocado, grão forte.
- **Editorial de revista de moda**: serifa display enorme, muito branco, foto vertical.
- **Interface/app** (com cuidado para não virar fintech): cards, chips, barra de busca.

## Como escolher
- Um estilo por coleção, e estilos bem distantes entre si (não dois "limpos" na mesma campanha).
- Combine o estilo com a função: jornal para ser lido, monumento/brutalista para parar o scroll, halftone/mapa para
  ser salvo, comercial para converter.
- Fonte de estilo (display com textura, caixa alta) só em títulos curtos; se a fonte tiver variações com textura,
  confirme com o designer qual usar (às vezes ele quer só a versão lisa).
