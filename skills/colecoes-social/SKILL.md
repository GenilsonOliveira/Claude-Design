---
name: colecoes-social
description: Cria coleções de posts para redes sociais (feed 4:5, carrossel, story) para qualquer marca ou cliente. Cobre o estudo da marca, a análise de referências, o sistema de coleções (carrossel de 5 + dia a dia em 5 estruturas, cada coleção com um estilo de edição próprio), a montagem com grid e espaçamento consistentes, a revisão e a entrega para aprovação. Use quando o pedido for "posts repetitivos", "criar coleções/layouts/templates para um cliente", "novo estilo de feed", "carrossel" ou "montar uma linha visual de social media". Para analisar uma única imagem a fundo, use a skill rea-design (esta skill a chama na etapa de referências).
---

# colecoes-social

Transforma "os posts estão bons, mas repetitivos" num **sistema de coleções**: a identidade da marca fica fixa
(cor, fontes, logo, grid) e o que varia é o **dispositivo gráfico** que carrega o texto (uma busca, uma ficha,
uma revista, um mapa, uma palavra gigante...). O post é tratado como **ferramenta de entrega na rede** (parar o
scroll, ser salvo, ser compartilhado, levar à ação), não como imagem bonita.

A skill é neutra: nada aqui é de um cliente. Os dados de cada cliente ficam no projeto dele, numa ficha de marca
(`references/ficha-de-marca.md`).

## Processo (siga a ordem; não pule para a montagem)

1. **Entender o pedido.** Quantas coleções, quantos posts, formatos (feed 1080x1350, story 1080x1920, carrossel),
   onde as amostras vão ficar (ferramenta de design, pasta, Doop...) e o prazo. Pergunte só o que não dá para
   deduzir. Registre num `BRIEF.md` do projeto.
2. **Estudar a marca** → `references/01-marca.md`. Site, redes, materiais existentes, regras do setor
   (saúde, direito, finanças têm regras de publicidade). Preencha a ficha de marca. Diagnostique o que já existe:
   por que está repetitivo (normalmente: uma ou duas fórmulas para tudo).
3. **Estudar as referências** → `references/02-referencias.md`. Post por post, com a skill **rea-design**
   (`rea-design inspect` nos representativos de cada pasta) e com os olhos: abrir cada imagem de verdade.
   Extrair o **sistema** (DNA, padrões reutilizáveis, função na rede), nunca copiar logo, texto ou foto.
   Folha de contato por pasta (`scripts/folha_contato.py`). Revisão própria depois dos agentes.
4. **Desenhar o sistema de coleções** → `references/03-colecoes.md`. Base comum (tokens, escala, margem, textura),
   4 a 5 coleções com nome, conceito em uma frase e função; cada uma com **carrossel de 5** e **dia a dia de 5**
   (A central, B esquerda, C direita, D check-list, E notícia) e um **estilo de edição** próprio
   (`references/04-estilos.md`).
5. **Montar** seguindo o ofício (`references/05-oficio.md`) e as regras aprendidas (`references/06-regras.md`).
   Uma coleção de cada vez; tokens de cor da marca; fotos preenchem a caixa; texto e layout por código, a IA só
   gera foto sem texto. Na ferramenta, veja o guia dela (Doop: `references/08-doop.md`).
6. **Revisar** cada arte por screenshot com o checklist (`references/07-revisao-entrega.md`) antes de mostrar.
   Corrigir e reconferir. Só dizer "pronto" do que foi visto renderizado.
7. **Apresentar e iterar com o designer.** Versões novas entram em **linha/página nova**; nunca apague nem
   sobrescreva o que está pronto sem pedido. Quando o designer edita à mão, leia antes de editar e preserve.
   Toda correção de padrão (tamanho de logo, margem, grid) vale para **todas as artes** do projeto.
8. **Entregar para aprovação**: exportar PNG no tamanho final, organizado por coleção/tipo, conferir tamanho e
   versão, e registrar decisões e aprendizados no estudo do projeto.

## Regras que não se negociam

- **Identidade fixa, dispositivo variável.** Cor, fontes, logo e grid são os da marca; uma coleção nova não
  inventa paleta. Cor nova ou família nova só com ok do cliente.
- **Um acento.** A cor de destaque aparece em um papel por peça (≤10% da área).
- **Grid e respiro consistentes** dentro da coleção: mesmas margens, rodapé na mesma altura, logo no mesmo lugar e
  tamanho em todas as artes. A distância da base da logo ao fim da arte = distância do topo ao cabeçalho.
- **Foto com fundo preenche a caixa ou a arte inteira**; só recorte sem fundo fica solto.
- **Dado na arte só com fonte** citada; sem promessa que o setor proíbe.
- **Sem emoji na arte**, sem texto gerado por IA dentro da imagem.
- **Não diga que terminou sem ter visto.** Screenshot de cada arte depois de cada mudança.

## Recursos

| Arquivo | Para quê |
|---|---|
| `references/01-marca.md` | Estudo de marca, diagnóstico, setores regulados |
| `references/ficha-de-marca.md` | Modelo da ficha de cada cliente (copiar para o projeto) |
| `references/02-referencias.md` | Método de estudo de referências + modelo de brief para agentes |
| `references/03-colecoes.md` | Sistema de coleções, dispositivos gráficos, ritmo de feed e carrossel |
| `references/04-estilos.md` | Catálogo de estilos de edição com receitas |
| `references/05-oficio.md` | Manual de ofício: escala, grid, hierarquia, cor, foto, textura |
| `references/06-regras.md` | Regras que vieram de erros reais (ler antes de montar) |
| `references/07-revisao-entrega.md` | Checklist de revisão e roteiro de entrega para aprovação |
| `references/08-doop.md` | Guia do My Doop (canvas HTML) e suas armadilhas |
| `scripts/folha_contato.py` | Folha de contato numerada de uma pasta de imagens |
| `scripts/halftone.py` | Foto → retícula em duas cores da marca |
| `scripts/degrade.py` | Gera degradê CSS suave (sem marca de divisão) |
