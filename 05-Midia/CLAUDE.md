# 05-Midia

Os arquivos pesados não ficam no cofre: ficam na **pasta de mídia ao lado do cofre** (`<cofre>-Midia/`). Ela **espelha o cofre**: a mídia de uma peça mora no mesmo caminho do arquivo da peça, sem o `.md`.

```
<cofre>-Midia/
├── 00-Entrada/       ← o dono joga aqui de qualquer jeito; o agente arruma
├── 02-Projetos/
│   └── <Negocio>/
│       ├── Marca/    ← logo, fontes, arquivos de marca
│       │   └── Logo/<Produto>/   ← o logo de um produto com identidade própria
│       └── <projeto>/4-Entregas/<tipo>/<AAAA-MM-DD-assunto>/
│           ├── bruto/      ← a gravação original
│           ├── trabalho/   ← projeto de edição, cortes, versões intermediárias
│           └── final/      ← só o que vai ao ar: <assunto>-9x16.mp4, <assunto>-16x9.mp4
├── Bancos/           ← o que se reutiliza: trilhas, efeitos, b-roll, molduras
└── _Arquivo/
```

## Regras
1. **O dono só joga na `00-Entrada`.** Organizar é trabalho do agente (Vídeo, Imagem ou o `/arrumar-cofre`). Não sabe de qual peça é: pergunta.
2. **Pasta da peça = nome do arquivo `.md` da peça.** Achou um, achou o outro. O campo `midia:` da peça aponta para lá.
3. **Em `final/` só a versão que vai ao ar**, com o formato no nome. As anteriores ficam em `trabalho/`.
4. **Nada de número de card ou de versão no nome.** O nome é o assunto.
5. **`Bancos/` só tem o que se reutiliza.** Gravação de uma peça nunca vai para lá.
