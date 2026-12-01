# 02 · Estudo de referências

O designer costuma trazer pastas de referências (Behance, Pinterest, prints), cada pasta com uma particularidade.
O objetivo é extrair **sistemas reutilizáveis**, não copiar artes.

## Método

1. **Inventário.** Liste as pastas e conte as imagens. Detecte **duplicatas** (hash ou comparação visual) e
   faixas/banners de separação: costuma haver menos material novo do que parece.
2. **Folha de contato por pasta** com `scripts/folha_contato.py` (miniaturas numeradas). Ajuda a ver séries,
   carrosséis inteiros e ritmo.
3. **Post por post, com os olhos.** Abrir cada imagem de verdade (não só a folha de contato). Para cada post:
   - papel provável (capa de carrossel, slide interno, CTA, dado, depoimento, dica, comparativo, oferta);
   - grid e composição (margens em px sobre 1080, colunas, peso, ordem de leitura);
   - tipografia (quantos estilos, contraste de pesos, escala em px, caixa, entrelinha, tracking; famílias são
     hipóteses);
   - cor (paleta, proporção fundo × acento);
   - tratamento de imagem (foto cheia, recorte, duotone, P&B, ilustração, 3D, textura);
   - recursos gráficos (selos, setas, numeração, ícones, molduras, "UI" como linguagem);
   - **função de entrega**: o que para o scroll, o que gera salvar/compartilhar, como leva ao próximo slide, CTA.
4. **Medir com a rea-design** em pelo menos 3 posts representativos por pasta:
   `rea-design inspect <img> --out <pasta>/evidencias/<nome>`. Separar medido × observado × hipótese.
5. **Síntese da pasta** (`<pasta>/DESIGN.md`):
   - o **DNA** em 3–5 linhas;
   - 3–6 **padrões reutilizáveis**, cada um com nome curto, esquema com proporções, receita (camadas de trás para
     frente, tamanhos em px, espaços, raios), formatos e funções;
   - **adaptação à marca**: como fica com a paleta e as fontes do cliente sem virar clichê do setor, e o que é
     arriscado para o setor;
   - 1–2 ideias de coleção de 5 layouts.
6. **Revisão própria.** Se usou agentes, olhe você mesmo as folhas de contato inteiras e confirme/corrija as
   análises. Registre as correções.

## Armadilhas conhecidas

- **PNG com transparência**: ao converter para JPG/folha de contato, o pixel transparente (0,0,0,0) vira **preto** e
  parece "tarja preta" que não existe. Componha sobre o fundo certo antes de julgar.
- **Duplicatas** inflam a pasta; **faixas de separação** não são posts.
- **Fonte identificada por olho é hipótese**; diga "parece uma grotesca condensada", não "é a fonte X".
- Pasta de "clichê do setor" também serve: vira a lista do que **não** fazer.

## Delegar a agentes (opcional, pastas grandes)

Uma pasta por agente, em paralelo. Brief mínimo (adapte):

```
Contexto: <marca em 3 linhas, paleta, fontes, tom, regras do setor, formatos>.
Pasta: <caminho>. Estude post por post (abra cada imagem). Para cada post registre: arquivo, papel, grid,
tipografia, cor, tratamento de imagem, recursos gráficos e função de entrega na rede.
Rode `rea-design inspect` em ≥3 posts representativos; saídas em <pasta-saida>/evidencias/.
Separe medido, observado e hipótese.
Síntese: DNA (3–5 linhas); 3–6 padrões reutilizáveis (nome, esquema com %, receita, formatos, funções);
adaptação à marca (o que muda, o que é arriscado para o setor); 1–2 ideias de coleção de 5 layouts.
Não copie logos, textos ou fotos: extraia o sistema.
Entrega: <pasta-saida>/DESIGN.md + contato.jpg (folha de contato numerada, ≤2400px).
Não altere nada fora da pasta de saída. Resposta final em até 25 linhas.
```

## Consolidação

Um `REVISAO-POST-A-POST.md` (uma linha por post) e uma tabela "pasta → DNA → o que levamos". As conclusões
transversais (ex.: "dado sempre com fonte", "série com template fixo e número resolve volume") viram regras do
sistema de coleções.
