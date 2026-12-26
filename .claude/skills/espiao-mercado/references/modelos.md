# Modelos

## Cabeçalho do dossiê

O do molde `_Sistema/Modelos/Projetos/Estudo/Dossie-{{Assunto}}.md`:

```yaml
---
tipo: dossie
categoria: "publico | concorrentes | referencias | tendencias"
assunto: "<Assunto>"
projetos: ["<Negocio>/<projeto>"]
fontes: <N>
agente: espiao
criado: AAAA-MM-DD
atualizado: AAAA-MM-DD
---
```

Os arquivos do `Bruto/` não precisam de cabeçalho: só o link e a data de cada fonte.

## Referência (uma linha de tabela ou um bloco)

| Campo | Exemplo |
|---|---|
| Link | https://… |
| Tipo | anúncio Meta · VSL · página · post · checkout |
| Visto em | 2027-10-23 |
| No ar desde | 2027-08-10 (75 dias) |
| Ângulo | dor · desejo · mecanismo novo · prova · inimigo comum · curiosidade |
| Formato | UGC · talking head · demonstração · carrossel · estático · VSL longa |
| Gancho | "…" (primeiros 3 segundos ou a primeira linha) |
| Por que importa | uma frase sobre este projeto |

## Dossiê (um por estudo: `Dossie-<Assunto>.md`)

```markdown
# Dossiê · <Assunto>

## Em 5 linhas
## O que levamos (o que fazer com isso)
## O que achamos (com a fonte de cada ponto em `Bruto/`)
## O que não sabemos
## Fontes
```

Em "O que achamos" entra o que a categoria pede:
- **Publico:** quem é, momento de vida, nível de consciência; dores (com as palavras dele); o que já tentou; objeções.
- **Concorrentes:** quem vende para ele (tabela: player · oferta · preço · ângulo principal · pontos de escala · link do estudo); ângulos e formatos que estão funcionando; lacunas (o que ninguém está falando).
- **Referencias:** 5 a 15 referências para estudar, cada uma com o porquê.

## Ficha de player

```markdown
# <Player>

- Site / @ / página Meta:
- Produtos e preços:
- Canais:
- Pontos de escala: (com evidência)
- Posicionamento em 1 frase:
- Estudado em:
```
