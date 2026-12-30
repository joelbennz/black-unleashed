# Custo, fontes e a regra do bolso

## Os três degraus (para cena paga)

Cena que não foi gravada sobe **um degrau de cada vez**. Só passa ao seguinte o que a pessoa aprovou.

| Degrau | O que é | Custo de referência por cena de 5 s | Serve para |
|---|---|---|---|
| **1 · Foto** | Imagem parada | Centavos | Aprovar a ideia, o enquadramento, o rosto e a marca antes de gastar mais |
| **2 · Teste** | Vídeo curto em baixa (480p) | ~US$ 0,60 | Ver movimento, boca, mãos; ainda barato para corrigir |
| **3 · Final** | 1080p, só do aprovado | ~US$ 1,80 | Só o que entra no vídeo |

Valores do teste do guia de referência (nov/2026). Cada fornecedor muda preço e créditos: **confirma sempre o custo no fornecedor antes de gerar** e mostra o orçamento inteiro à pessoa. O banco grátis não entra nesta escada: não gera, só busca.

## A regra do bolso

1. **Teto escrito antes.** "Teto: US$ 20." Sem teto, nada de cena paga.
2. **Orçamento primeiro:**

```bash
python .claude/skills/video-unleashed/scripts/bv.py custo --foto 4 --teste 4 --final 3 --teto 20
```

Calcula `4×0,05 + 4×0,60 + 3×1,80 = 8,00` e diz se cabe no teto (sai com código 2 se estourar). Cada cena foto+teste+final custa cerca de US$ 2,45 nas condições de referência; o guia gastou ~US$ 15 num criativo de 35 s com ~9 cenas e teto de US$ 20.
3. **Gastou, mostra o recibo.** Guarda em `trabalho/` o ficheiro, o prompt, o custo e a fonte. Nada de gasto invisível.
4. **Chave nunca no chat.** A chave de API vive no ambiente/segredo local. O pedido à pessoa é: "cola a chave no Terminal, no comando que te dou". Não a repetir em respostas nem em relatórios.

## As três fontes

| Fonte | O que cria | Como se paga | Como se liga |
|---|---|---|---|
| **Higgsfield (API)** | Cenas novas com o clone da pessoa, com rosto, em qualquer lugar | Crédito na API, gasto por geração. Não precisa do plano mensal do site | Conta em `cloud.higgsfield.ai`, crédito, chave de API; a chave fica no computador |
| **Magnific (conector)** | Fundos, B-roll, efeitos sobre o take real (o material a derreter em ouro, a virar desenho) | Créditos do plano mensal; tudo pelo conector gasta crédito | Conector personalizado no Claude: `https://mcp.magnific.com`, depois login |
| **Banco grátis (Pixabay, Pexels)** | Não cria: busca vídeos reais de uso livre para ilustrar frases | Grátis | Conta grátis + chave de API guardada no computador |

### Higgsfield em 4 passos

1. Criar conta na plataforma de **API** (não no plano mensal do site).
2. Meter pouco crédito e começar pequeno.
3. Criar chave de API.
4. Pedir ao agente para ligar; o comando pede a chave no Terminal local.

**Clone:** com 2 ou 3 fotos de frente bem iluminadas (uma vez), o agente cria o clone nas nuvens do fornecedor. Depois é só pedir a cena. **Pessoa real:** só com autorização (regra de privacidade do modelo). Rosto nunca se descreve em palavra: usa-se a foto/ID da pessoa.

### Magnific em 4 passos

1. Ter plano do Magnific.
2. No Claude: Configurações → Conectores → adicionar conector personalizado.
3. Nome `Magnific`; endereço `https://mcp.magnific.com`.
4. Clicar em conectar e entrar na conta. Antes de gerar, o agente consulta o custo e pede ok.

### Banco grátis: como pedir bem

- Pede **a imagem concreta**, não a ideia: "mãos a digitar num portátil", não "produtividade".
- Vídeo em pé é minoria; o editor corta um horizontal em 4K quando é preciso, mas prefere vertical 1080×1920.
- Evita clipe com texto, marca visível ou rosto que pareça depoimento.
- O clipe ilustra uma frase, não é a estrela do vídeo.
- Cada banco usa a sua chave; os vídeos não podem ser redistribuídos como banco.

Comando:

```bash
python .claude/skills/video-cena-unleashed/scripts/broll.py --termo "maos a digitar num portatil" --fonte pixabay --saida trabalho/broll --orientacao vertical --n 3 --baixar 1
```

Escreve `recibo.json` com id, página, autor, licença, resolução,URL e ficheiro. A chave vem de `PIXABAY_API_KEY` ou `PEXELS_API_KEY`. Sem chave, explica o que falta e não inventa resultados.

## Por que a foto primeiro poupa dinheiro

Errar uma foto custa centavos e resolve-se em segundos. Errar um vídeo em alta custa dólares e minutos. A ordem que economiza é sempre: **frase → foto → ok → teste 480p → ok → final 1080p**. Escreve o custo real de cada degrau no relatório da peça.
