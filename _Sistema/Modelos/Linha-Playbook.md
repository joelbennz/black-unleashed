# Modelo · linha nova no playbook

> Usado pelo `/guardar-resultado` para sugerir o que aprender com um resultado. A linha só entra com ok da pessoa, e entra **no fim** do playbook do dono (`03-Validados/Meu-Playbook-<Área>.md`), sem mexer no que já estava. Nunca nos playbooks de `01-Base/`: esses são do produto e uma atualização pode trocá-los.

```markdown
- **{{AAAA-MM-DD}} · {{regra curta, no imperativo}}.** {{Por que: o número e a peça que provaram}}. Ver [[{{nome do arquivo em 03-Validados}}]].
```

Exemplo:

```markdown
- **2027-10-21 · Abra o anúncio com a pergunta que o cliente faz a si mesmo.** O gancho "Por que minhas costas doem só de manhã?" teve 3,2% de cliques contra 1,1% do anterior. Ver [[2027-10-21-resultado-anuncio-dor-nas-costas]].
```

Validado pelo dono (sem número ainda):

```markdown
- **{{AAAA-MM-DD}} · Preferência do dono (sem número ainda): {{regra curta, no imperativo}}.** {{Por que: o porquê da pessoa}}. Ver [[{{nome do arquivo em 03-Validados}}]].
```

Exemplo:

```markdown
- **2027-10-28 · Preferência do dono (sem número ainda): abra o roteiro da VSL com a cena do cliente antes da promessa.** "É como eu falo com o cliente na vida real." Ver [[2027-10-28-resultado-abertura-vsl-cena]].
```

Regras:

- Uma regra por linha. Curta.
- Vira regra o que tem número ou o que o dono validou com o porquê (`validado_por` do registro). Só o número prova que vende: a linha do dono sempre diz "Preferência do dono (sem número ainda)". Palpite sem número e sem o ok do dono não entra.
- Quando o validado pelo dono ganhar número, acrescente no fim a linha nova com o número. A antiga fica.
- Se já existe uma regra parecida no playbook do dono, sugira completar a que existe em vez de criar outra.
