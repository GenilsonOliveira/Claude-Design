# Claude-Design

Skills de design para o [Claude Code](https://claude.com/claude-code).

## Skills

| Skill | O que faz |
|---|---|
| [`colecoes-social`](skills/colecoes-social/SKILL.md) | Cria coleções de posts para redes sociais para qualquer marca. Cobre o estudo da marca e das referências, o sistema de coleções (carrossel de 5 e dia a dia de 5, cada coleção com um estilo de edição), a montagem com grid consistente, a revisão e a entrega para aprovação. Usa a skill `rea-design` na etapa de referências. |

## Instalação

Copie a pasta da skill para a pasta de skills do Claude Code:

```bash
git clone https://github.com/GenilsonOliveira/Claude-Design.git
cp -r Claude-Design/skills/colecoes-social ~/.claude/skills/
```

No Windows (PowerShell):

```powershell
Copy-Item -Recurse Claude-Design\skills\colecoes-social $HOME\.claude\skills\
```

Os scripts em `scripts/` precisam de Python 3 com Pillow (`pip install pillow`).

## Princípios

- A skill é neutra: os dados de cada cliente (paleta, fontes, logo, regras do setor) ficam na ficha de marca do
  projeto dele, nunca na skill.
- As regras em `references/06-regras.md` vieram de rodadas reais de aprovação. Leia esse arquivo antes de montar.
