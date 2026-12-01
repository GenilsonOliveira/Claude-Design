# 06 · Regras que vieram de erros reais

Cada regra abaixo custou uma rodada de retrabalho. Leia antes de montar.

## Processo com o designer
1. **Nunca apague nem sobrescreva o que está pronto** sem pedido explícito. Versão nova vai em linha ou página nova
   ao lado da anterior, para comparar. O designer apaga o que não quiser.
2. **O designer edita à mão.** Antes de editar uma arte, leia o estado atual (na ferramenta, não da memória) e
   preserve as edições dele (camadas escondidas, bordas, cores ajustadas).
3. **Quando ele corrige uma arte à mão, entenda a intenção e generalize** ("foto inteira com esfumado" → aplicar o
   estilo nas outras numa versão nova) e limpe a implementação (ex.: div girado com translate → overlay simples).
4. **Correção de padrão é global.** Tamanho de logo, margem, grid, cor de um elemento fixo: aplique em **todas** as
   artes do projeto (todas as coleções, carrosséis, versões ativas), não só na que está na conversa. Use agentes em
   paralelo se forem muitas, e confira por amostragem as de maior risco.
5. **Pergunte uma vez quando a ambiguidade muda o resultado** (ex.: "Mapa do Corpo" era a página de posts e não os
   carrosséis com nome parecido). Se o designer diz "ainda não mudou?", você aplicou no lugar errado: liste onde
   aplicou e onde ele está olhando.
6. **Uma variação pedida = só ela** ("use apenas a lisa" → só a versão sem textura da fonte, em todos os lugares).

## Layout
7. **Logo padronizada**: mesma largura em todas as artes (ex.: 185px em 1080), alinhada à margem do cabeçalho, com a
   **base à mesma distância do fim da arte que o topo do cabeçalho tem do início**. Sem margens negativas.
8. **Rodapé na mesma altura** em todas as artes da coleção; linha divisória ~24–26px acima do topo da logo; textos do
   rodapé centrados verticalmente na altura da logo.
9. **Sem faixas vazias** entre conteúdo e rodapé; distribua os blocos (ex.: legendas de um diagrama com espaço igual
   entre si).
10. **Texto justificado em coluna estreita abre buracos** entre palavras. Use uma coluna alinhada à esquerda.
11. **Foto da mesma largura da coluna de texto** (não mais estreita, sem motivo).
12. **CTA em coluna estreita quebra linha**: encurte o texto ("Agende na bio") com `white-space:nowrap`.
13. Ao aumentar um elemento fixo (logo), verifique colisão com o conteúdo acima (≥24px) e ajuste o mínimo.

## Degradê e foto
14. **Degradê com 2–3 paradas deixa marca de divisão.** Gere 12+ paradas numa curva suave (smoothstep) com
    `scripts/degrade.py`. Escreva as cores em rgba explícito.
15. Esfumado em tela cheia funciona com foto de **cena aberta**; com foto de detalhe, prefira bloco.
16. Na fade inferior, não deixe o esfumado engolir o sujeito: comece a transição abaixo do rosto.
17. Cabeçalho sobre foto clara precisa de escurecimento no topo (gradiente 0,6–0,75 → 0) para ler.

## Conteúdo
18. **Atribuição correta de dado**: confira a frase do estudo ("projeção X por causa do envelhecimento da
    população", não "se nada mudar"). Fonte e ano na arte.
19. Texto de exemplo (horários, preços, nomes) marcado como **exemplo, confirmar com a unidade**.
20. Copy de saúde/direito/finanças é validada pelo cliente.

## Ferramenta e ambiente
21. Downloads em lote de um servidor podem dar **HTTP 429**: pausas de 1–2s e retry com espera crescente.
22. Exportar sempre com a **versão atual** do frame (parâmetro de versão/cache) e conferir uma arte baixada.
23. Fontes de biblioteca com nome exato (inclusive ™ e acentos); teste num frame antes de aplicar em lote.
