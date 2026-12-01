# 05 · Manual de ofício (posts 1080x1350)

Síntese de Butterick (*Practical Typography*), Refactoring UI, Müller-Brockmann (*Grid Systems*), modular scale,
Utopia, IBM Carbon, Material 3, Radix Colors, Adobe Leonardo, APCA e técnicas de grão/halftone em CSS/SVG.
Os valores são ponto de partida; ajuste à escala da marca (se a marca já tem título 90 / subtítulo 45, ancore nela).

**Unidade base 9px**: 1080 = 120×9 e 1350 = 150×9. Grid e tipografia na mesma grade.

## Escala e tipo
1. **Escala fechada**: `20 · 30 · 45 · 68 · 90 · 135 · 180` (+ monumentos 300–560). Nenhum tamanho fora dela.
   Encolher título desce degrau (90 → 68), não pixel.
2. **Entrelinha**: título 0,95–1,1; subtítulo ~1,2; texto 1,4–1,5; legenda ~1,35.
3. **Tracking pelo tamanho**: 135–180 → −0,03em; 90 → −0,02em; 45 → −0,01em; 30 → 0; caixa alta pequena → +0,06 a
   +0,12em. Nunca tracking positivo em caixa baixa.
4. **Medida**: título ≤3 linhas (12–18 caracteres/linha); apoio ≤3 linhas (25–40 caracteres/linha). Se passar,
   corte o texto, não a fonte.
5. `text-wrap: balance` no título, `pretty` no apoio. Sem palavra sozinha na última linha.
6. **Uma ênfase por vez** (peso *ou* itálico *ou* cor). Aspas e travessões tipográficos.

## Margens, grid e respiro
7. **Margem 81px** (9 módulos) nos quatro lados é o padrão; molduras editoriais usam 54–60. O perfil do Instagram
   corta o feed em 3:4, então nada importante a menos de ~40px da borda lateral.
8. **Grid de 12 colunas** (coluna 60, gutter 18 em 918 úteis); texto em 7–8 colunas, o resto respira.
9. **Respiro em degraus**: 9–18 dentro do grupo; 36–54 entre grupos; 81–108 entre bloco de texto e logo/CTA.
   **Espaço entre grupos ≥ 2× o espaço dentro do grupo.**
10. **≥40% da área sem texto.**
11. **Sem buracos**: o conteúdo distribui a altura útil. Se sobra faixa vazia entre o último bloco e o rodapé,
    redistribua (suba o rodapé não; desça/espaçe os blocos ou aumente a foto).

## Hierarquia e contraste
12. **Três níveis**, nunca mais (título, subtítulo, apoio/assinatura).
13. Cada nível difere do vizinho em **dois eixos** (tamanho + peso, ou tamanho + cor).
14. Contraste de pesos ≥300 (800 × 400, ou 300 × 600). Peso 300 só a partir de ~60px.
15. Texto secundário por **opacidade** da cor principal (100 / 85 / 70%), não cinza sobre cor.
16. **APCA**: Lc ≥60 título negrito, ≥75 subtítulo, ≥90 texto pequeno, medido no **pior pixel** da foto atrás.
    Se falhar, escureça o esfumado, não aumente a fonte.

## Alinhamento
17. **Um eixo por peça** (tudo à esquerda na mesma coluna); centralizado só em capa curta.
18. Alinhamento óptico: letras redondas e aspas penduradas saem 2–4% do corpo para fora da margem.
19. `text-box: trim-both cap alphabetic` para o topo da maiúscula encostar na margem de verdade.
20. **Logo e carimbo** alinhados à margem/coluna do conteúdo, nunca "soltos no canto" com margem própria.

## Cor
21. Acento em ≤10% da área e **um** papel por peça.
22. Texto no acento só ≥68px negrito; abaixo disso o acento vira fundo de faixa.
23. Neutros puxados para a marca (off-white quente, tinta quase preta da cor da marca) no lugar de branco/preto puros.
24. Escalas em OKLCH (clarear = mudar L); interpolar degradês em OKLCH para não sujar o meio.

## Foto
25. Foto com fundo **preenche a caixa ou a arte**; ponto focal com `object-position`/`background-position`, oposto ao
    texto. Recorte sem fundo é o único que fica solto.
26. Esfumado **só do lado do texto**, com curva suave (`scripts/degrade.py`), nunca 2–3 paradas lineares.
27. Foto de cena aberta aceita esfumado na arte inteira; foto de detalhe fica melhor em bloco (coluna/faixa).
28. Expressão da pessoa coerente com a mensagem (comercial pede alívio/rotina, não dor).
29. Duotone/halftone nunca em pele em close; ok em objeto, cena, anatomia.

## Textura
30. **Uma textura por peça** (grão *ou* halftone *ou* papel).
31. Grão: `feTurbulence` fractalNoise, baseFrequency 0,65–0,9, 2–3 oitavas, **seed fixa**, 4–16% em
    multiply (fundo claro) ou soft-light (escuro). Camada acima da foto e abaixo do texto. Se dá para notar no
    celular, está forte demais.
