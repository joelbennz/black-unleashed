#!/usr/bin/env python3
# BLACK UNLEASHED · cardápio visual das skills · código original (OPR-68)
"""Cardápio visual das skills: junta os cardapio/itens.json de todas as skills num só Cardapio.html (offline, na
marca do aluno) e acha uma peça pelo código do pedido.

Uso (da raiz do cofre ou de qualquer lugar):
  python3 .claude/skills/cardapio/cardapio.py gerar [--marca <marca.json>] [--saida <arquivo.html>] [--abrir]
  python3 .claude/skills/cardapio/cardapio.py busca <codigo> [<codigo> ...]   # ex.: video:recibo  (JSON na saída)
  python3 .claude/skills/cardapio/cardapio.py lista [--aba video|pagina|movimento]
  python3 .claude/skills/cardapio/cardapio.py valida
  (bancos de mídia, OPR-83: gerar também monta 01-Base/Cardapio/Bancos/; --sem-bancos pula. Códigos banco:<banco>:<cat>:<slug>)

gerar: lê .claude/skills/*/cardapio/itens.json; para cada item com previa.tipo = peca-html monta a peça do
estudio-video na marca (efeitos/_base/montar.py, com a mídia de ensaio) e embute tudo no HTML (GSAP, fontes, mídia em
data URI). Nada vem da rede e nada é pago. Saída padrão: 01-Base/Cardapio/Cardapio.html.
"""
import argparse
import base64
import datetime
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CODIGO_RE = re.compile(r"^(video|pagina|movimento|banco):[a-z0-9-]+(:[a-z0-9-]+)*$")
ABAS = [("video", "Vídeo"), ("pagina", "Página"), ("movimento", "Movimentos")]
OBRIGATORIOS = ["codigo", "nome", "categoria", "quando_usar", "onde", "previa"]


def raiz_cofre():
    for p in [AQUI, *AQUI.parents]:
        if (p / ".claude" / "skills").is_dir() and p.name != ".claude":
            return p
    sys.exit("✗ raiz do cofre não achada (pasta com .claude/skills)")


RAIZ = raiz_cofre()
SKILLS = RAIZ / ".claude" / "skills"
EFEITOS = SKILLS / "estudio-video" / "efeitos"
AREA_PREVIA = [80, 200, 1000, 1700]


# ---------------------------------------------------------------- cofre leve (OPR-148)
def _caminhos():
    """O helper único da gêmea (estudio-video/scripts/caminhos.py), carregado pelo arquivo (sem mexer no sys.path)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("caminhos", SKILLS / "estudio-video" / "scripts" / "caminhos.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


caminhos = _caminhos()


def fisico(rel):
    """Caminho lógico do itens.json -> onde o arquivo está hoje (cofre, se ainda não mudou; senão a gêmea)."""
    return caminhos.acha(rel, RAIZ) or RAIZ / rel


def cache():
    """Cache de ensaio do gerador: mora na gêmea (lógico: .claude/skills/cardapio/_cache). Sem gêmea, para."""
    return caminhos.pesado(AQUI / "_cache", RAIZ)


# ---------------------------------------------------------------- itens
def carrega(estrito=False):
    """Todos os itens de todas as skills. Devolve (abas, problemas). abas[aba] = {titulo, categorias, itens}."""
    abas = {a: {"titulo": t, "categorias": [], "itens": []} for a, t in ABAS}
    problemas, vistos = [], {}
    # OPR-75: uma skill pode ter vários itens*.json, e um módulo dela (ex.: estudio-video/studio/) o seu próprio
    arqs = sorted(set(SKILLS.glob("*/cardapio/itens*.json")) | set(SKILLS.glob("*/*/cardapio/itens*.json")))
    docs = []
    for arq in arqs:
        rel = arq.relative_to(RAIZ)
        try:
            docs.append((arq, json.loads(arq.read_text(encoding="utf-8"))))
        except ValueError as e:
            problemas.append(f"{rel}: JSON inválido ({e})")
    # OPR-82: "ordem" (opcional, padrão 50) decide a vez do arquivo na aba e nas subabas; empate = ordem do caminho
    docs.sort(key=lambda d: (d[1].get("ordem", 50) if isinstance(d[1].get("ordem", 50), (int, float)) else 50,
                             str(d[0])))
    for arq, doc in docs:
        rel = arq.relative_to(RAIZ)
        aba = doc.get("aba")
        if aba not in abas:
            problemas.append(f"{rel}: aba '{aba}' não existe (video, pagina, movimento)")
            continue
        if doc.get("titulo_aba"):
            abas[aba]["titulo"] = doc["titulo_aba"]
        for c in doc.get("ordem_categorias", []):
            if c not in abas[aba]["categorias"]:
                abas[aba]["categorias"].append(c)
        for it in doc.get("itens", []):
            falta = [k for k in OBRIGATORIOS if not it.get(k)]
            cod = it.get("codigo", "?")
            if falta:
                problemas.append(f"{rel}: {cod} sem {', '.join(falta)}")
                continue
            # OPR-79: a aba Movimentos usa o padrão novo video:movimento:<slug> (o antigo movimento:<id> continua valendo)
            # OPR-85: e os movimentos de página, pagina:movimento:<slug> (biblioteca de animações do pagina-foda)
            prefixos = (aba + ":", "video:movimento:", "pagina:movimento:") if aba == "movimento" else (aba + ":",)
            if not CODIGO_RE.match(cod) or not cod.startswith(prefixos):
                problemas.append(f"{rel}: código '{cod}' fora do padrão (começa por '{prefixos[-1]}', só a-z 0-9 - e :)")
                continue
            if cod in vistos:
                problemas.append(f"{rel}: código '{cod}' repetido (já está em {vistos[cod]})")
                continue
            # peça de banco que chega por download não é problema enquanto não foi baixada
            if not fisico(it["onde"]).exists() and not _vem_por_download(it):
                problemas.append(f"{rel}: {cod} aponta para '{it['onde']}', que não existe")
            vistos[cod] = rel
            it = dict(it, skill=doc.get("skill"), aba=aba)
            if doc.get("subaba") and not it.get("subaba"):      # OPR-75: subaba (Efeitos Studio, Legendas, Peças Unleashed)
                it["subaba"] = doc["subaba"]
            if it["categoria"] not in abas[aba]["categorias"]:
                abas[aba]["categorias"].append(it["categoria"])
            abas[aba]["itens"].append(it)
    idx = todos(abas)                                 # OPR-85: ver_tambem aponta para item que existe (referência, não cópia)
    for a in abas.values():
        for it in a["itens"]:
            for c in it.get("ver_tambem", []):
                if c not in idx:
                    problemas.append(f"{it['codigo']}: ver_tambem '{c}' não está em nenhum itens.json")
    if estrito and problemas:
        sys.exit("✗ itens.json com problema:\n  " + "\n  ".join(problemas))
    return abas, problemas


def todos(abas):
    return {it["codigo"]: it for a in abas.values() for it in a["itens"]}


# ---------------------------------------------------------------- busca (contrato dos agentes)
def resolve(it):
    """O que um agente precisa para usar a peça do código: pasta, arquivos e como montar."""
    pasta = caminhos.real(it["onde"], RAIZ)
    r = {"codigo": it["codigo"], "nome": it["nome"], "aba": it["aba"], "skill": it.get("skill"),
         "categoria": it["categoria"], "o_que_faz": it.get("o_que_faz", ""), "quando_usar": it["quando_usar"],
         "estado": it.get("estado", ""), "aviso": it.get("aviso", ""), "onde": str(pasta)}
    if it.get("ver_tambem"):                          # OPR-85: o item parecido de outra aba (use o código dele lá)
        r["ver_tambem"] = it["ver_tambem"]
    kit = RAIZ / ".claude" / "skills" / "pagina-foda" / "kit"
    efeitos_pagina = RAIZ / ".claude" / "skills" / "pagina-foda" / "padrao" / "animacoes" / "efeitos"
    if kit in pasta.parents and pasta.is_dir() and (pasta / "componente.tsx").exists():   # padrão do kit de seções de página
        r["padrao"] = pasta.name.split("-", 1)[0]
        r["arquivos"] = {n: str(pasta / n) for n in ("LEIA-ME.md", "componente.tsx", "demo.tsx", "licenca.txt", "previa.webm")
                         if (pasta / n).exists()}
        r["como_usar"] = ("Padrão próprio do kit da pagina-foda. Leia o LEIA-ME.md (o que faz, props, cuidados), copie o "
                          "componente.tsx para components/ do projeto e monte como no demo.tsx, com o texto e as imagens do "
                          "cliente e as cores do DESIGN.md. A previa.webm mostra a seção em movimento. Cite no comentário da "
                          "seção: " + it["codigo"] + ".")
    elif pasta == kit / "icones":                     # ícones: pacotes oficiais do npm, instalados por projeto
        r["arquivos"] = {n: str(pasta / n) for n in ("LEIA-ME.md", "LICENCAS.md") if (pasta / n).exists()}
        r["como_usar"] = ("Ícones vêm de pacote oficial do npm, instalado no projeto (um pacote por página). Leia o LEIA-ME.md "
                          "e o LICENCAS.md antes de escolher; nunca instale pacote pago nem copie os ícones para o cofre.")
    elif it["aba"] == "pagina" and pasta.parent == efeitos_pagina:   # ficha de página que hoje é um efeito da biblioteca de animações
        anim = efeitos_pagina.parent
        r["arquivos"] = {"efeito": str(pasta), "base.js": str(anim / "base.js"), "README.md": str(anim / "README.md"),
                         "biblioteca.html": str(anim / "biblioteca.html"),
                         "apontamentos": str(kit / "apontamentos-animacoes" / "LEIA-ME.md")}
        r["como_usar"] = ("Este código usa um efeito da biblioteca de animações da pagina-foda. Siga os 4 passos de "
                          "'apontamentos' (base.js uma vez, as classes .vm-* da biblioteca.html, a marcação e o script do "
                          "arquivo 'efeito', cores pelo DESIGN.md) e as regras do README.md. Cite no comentário da seção: "
                          + it["codigo"] + ".")
    elif it.get("substitui"):                         # OPR-110: código de terceiro já trocado pela nossa peça (mesmo código)
        r["substitui"] = it["substitui"]
        r["arquivos"] = {n: str(pasta / n) for n in ("LEIA-ME.md", "efeito.html", "parametros.json") if (pasta / n).exists()}
        if pasta.parent.name == "legendas":
            r["como_usar"] = (f"Legenda própria '{pasta.name}' (motor efeitos/legendas/_motor.js, mesmo arquivo de falas da "
                              "`legenda`). Leia o LEIA-ME.md (onde senta, quando cai para outra) e siga o 'Como usar' dele.")
        else:
            r["como_usar"] = ("Peça própria (código nosso). Leia o LEIA-ME.md (quando usar, onde falha, bloco `precisa`), "
                              "confira o bruto com efeitos/checa-bruto, copie o parametros.json para a cena e monte com: python3 "
                              + str(EFEITOS / "_base" / "montar.py") + f" {pasta.name} --params <cena>.json --marca "
                              "$P/marca.json --projeto $P/pecas --id <C03> [--de <s>]")
    elif it["codigo"].startswith("video:efeito:"):      # OPR-75: efeito do módulo Studio (ALUNO desde o OPR-108)
        r["arquivos"] = {n: str(pasta / n) for n in ("effect.md", "slot.json", "build.py", "prep.py") if (pasta / n).exists()}
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["como_usar"] = ("Leia o effect.md inteiro (filmagem que precisa, o que quebra, material do aluno). Confira a "
                          "filmagem com studio/scripts/footage_check.py, monte o slot com o build.py da pasta e ponha no "
                          "reel com studio/scripts/fx_add.py <projeto> <slot>; depois build_reel.py.")
    elif it["codigo"].startswith("video:legenda:"):   # OPR-75: estilo de legenda do módulo Studio
        r["arquivos"] = {"styles.json": str(pasta), "captions.md": str(pasta.parent.parent / "references" / "captions.md"),
                         "captions.py": str(pasta.parent.parent / "engine" / "captions.py")}
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["estilo"] = it.get("estilo") or it["codigo"].rsplit(":", 1)[1]
        r["como_usar"] = (f"No plan.json do reel ponha \"caption\": \"{r['estilo']}\" (ou --caption {r['estilo']}) e rode "
                          "studio/scripts/build_reel.py <projeto>. Leia references/captions.md (marcas num/key/emph/cta, onde a "
                          "legenda senta).")
    elif re.match(r"video:(transicao|overlay|moldura|textura):", it["codigo"]):   # OPR-76: efeitos do banco
        r["arquivos"] = {pasta.name: str(pasta)}
        if it.get("som_casado"):
            r["arquivos"]["som_casado"] = str(caminhos.real(it["som_casado"], RAIZ))
        r["mistura"] = it.get("mistura", "")
        r["id_catalogo"] = it.get("id_catalogo", "")
        r["codigo_banco"] = it.get("codigo_banco", "")
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["como_usar"] = ("Arquivo pronto do banco de mídia (1080x1920). Ponha por cima do vídeo na mistura do item "
                          "(screen = tela: o preto some; overlay = sobreposição; webm/png com transparência = normal), "
                          "no momento do 'o_que_faz' (corte ou pico). Ficha completa: catalogo/efeitos.json "
                          "do banco da peça, pelo id_catalogo.")
    elif re.match(r"video:(lut|som|trilha):", it["codigo"]):   # OPR-77: cor, sons e trilhas dos bancos
        r["arquivos"] = {pasta.name: str(pasta)}
        r["banco"] = it.get("banco", "")
        r["id_catalogo"] = it.get("id_catalogo", "")
        r["codigo_banco"] = it.get("codigo_banco", "")
        r["nivel"] = it.get("nivel", "")
        if it["codigo"].startswith("video:lut:"):
            r["como_usar"] = ("LUT .cube pronta: aplique no vídeo inteiro com ffmpeg -vf \"lut3d=file='<onde>'\" (ou no "
                              "motor do estudio-video pelo id_catalogo). Confira a pele num quadro antes de renderizar. "
                              "Respeite o aviso (log: nunca em celular).")
        else:
            r["como_usar"] = ("Arquivo de áudio pronto (já normalizado pela régua do banco): use o caminho de 'onde' na "
                              "edição; som curto entra no ponto forte, trilha entra baixa sob a voz. Cite o código no plano "
                              "de cenas (peca: \"" + it["codigo"] + "\") para o Revisor conferir.")
    elif re.match(r"video:(icone-3d|icone-traco|objeto-3d|fonte|carrossel):", it["codigo"]):   # OPR-78
        tipo = it["codigo"].split(":")[1]
        r["arquivos"] = {Path(x).name: str(caminhos.real(x, RAIZ)) for x in it.get("arquivos", [])} or {pasta.name: str(pasta)}
        r["licenca"] = str(caminhos.real(it["licenca"], RAIZ)) if it.get("licenca") else ""
        r["nivel"] = it.get("nivel", "")
        r["banco"] = it.get("banco", "")
        r["id_catalogo"] = it.get("id_catalogo", "")
        r["codigo_banco"] = it.get("codigo_banco", "")
        r["como_usar"] = {
            "icone-3d": "PNG com transparência (1024 px; Fluent 256 px, use até ~260 px na tela). Entra por cima do vídeo "
                        "no momento da palavra (quando_usar), com entrada curta (pop/escala). Leia o recibo em 'licenca'.",
            "icone-traco": "SVG Lucide (traço, currentColor): troque stroke para a cor da marca e use em lista, passo ou "
                           "rótulo (vídeo ou página). Mantenha o aviso ISC (acervo/icones-traco/LICENSE-lucide.txt).",
            "objeto-3d": "WebM com transparência (ou PNG): ponha por cima do vídeo em mistura normal, no momento do "
                         "quando_usar. O clip do cardápio é só a prévia (3 s, 480p); use o arquivo de 'onde'.",
            "fonte": "Arquivo(s) em 'arquivos': carregue com @font-face na cena (HyperFrames) ou passe o caminho no "
                     "marca.json (fontes.titulo/apoio).",
            "carrossel": "Look do carrossel (módulo Studio): siga carrossel/SKILL.md e peça o carrossel "
                         "nesse look (carousel.py look default \"<nome>\"); a prévia é o slide 1 do sample.json do look.",
        }[tipo] + " Cite o código no plano (peca: \"" + it["codigo"] + "\") para o Revisor conferir."
        if not r["licenca"]:                          # o recibo não vem neste cofre: a licença está descrita no item
            r["como_usar"] = r["como_usar"].replace(" Leia o recibo em 'licenca'.", " A licença está em 'o_que_faz'.")
    elif it["codigo"].startswith("video:motion-3d:"):   # motion em 3D: modelo pronto da rcx-blender-studio
        sk = RAIZ / ".claude" / "skills" / "rcx-blender-studio"
        r["arquivos"] = {"modelo": str(pasta), "SKILL.md": str(sk / "SKILL.md"), "motion.md": str(sk / "references" / "motion.md")}
        r["como_usar"] = it["como_usar"]
    elif it["codigo"].startswith("video:motion:"):    # OPR-82: cena do kit Motion Studio (render(t) determinístico)
        kit = RAIZ / ".claude" / "skills" / "estudio-video" / "motion-studio"
        r["arquivos"] = {"cena": str(pasta), "kit": str(kit / "kit"), "SKILL.md": str(kit / "SKILL.md"),
                         "inteligencia": str(kit / "references" / "inteligencia" / "00_LEIA-PRIMEIRO.md")}
        r["trecho_s"] = it.get("trecho_s")
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["como_usar"] = it.get("como_usar") or "Leia o SKILL.md do motion-studio (seção 0: kit) antes de montar."
    elif it["codigo"].startswith("video:broll:"):     # OPR-82: b-roll pronto (acervo / Banco-Estudio)
        r["arquivos"] = {pasta.name: str(pasta)}
        r["banco"] = it.get("banco", "")
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["como_usar"] = ("Clip 9:16 pronto: entra por cima da fala como cobertura (corte seco no começo da frase que "
                          "fala do assunto), sem o áudio dele. Cite o código no plano de cenas (peca: \"" + it["codigo"] +
                          "\") para o Revisor conferir. Respeite o aviso do item.")
    elif it["aba"] == "video" and it["previa"].get("tipo") == "peca-html":
        chave = it["previa"].get("peca") or it["codigo"].rsplit(":", 1)[1]
        r["arquivos"] = {n: str(pasta / n) for n in ("peca.html", "parametros.json", "README.md") if (pasta / n).exists()}
        r["como_usar"] = ("Leia o README.md (quando usar, onde falha, som), copie o parametros.json para a cena e preencha "
                          "pelo _como_preencher; monte com: python3 " + str(EFEITOS / "_base" / "montar.py") +
                          f" {chave} --params <cena>.json --marca $P/marca.json --projeto $P/pecas --id <C03> [--de <s>]")
    elif it["codigo"].startswith("pagina:movimento:"):  # OPR-85: movimento de página (biblioteca de animações, JS puro)
        anim = pasta.parent.parent
        r["arquivos"] = {"efeito": str(pasta), "base.js": str(anim / "base.js"), "README.md": str(anim / "README.md"),
                         "biblioteca.html": str(anim / "biblioteca.html"), "react-fx.tsx": str(anim / "react-fx.tsx")}
        r["efeito"] = it.get("efeito", "")
        r["clip_demo"] = str(fisico(it["previa"]["arquivo"])) if it["previa"].get("arquivo") else ""
        r["como_usar"] = ("Leia o README.md da biblioteca (regras: uma assinatura por dobra, celular primeiro, no máximo 1 ou 2 "
                          "canvas pesados). Cole o base.js uma vez, a marcação e o script do arquivo 'efeito' e chame "
                          f"FX.{r['efeito']}(elemento, {{ replay(){{}} }}); copie as classes .vm-* do <style> da biblioteca.html e "
                          "troque as cores pelas da marca. Em Next.js: componente \"use client\" com useEffect (ver react-fx.tsx). "
                          "Cite o código no comentário da seção (movimento: " + it["codigo"] + ").")
    elif it["aba"] == "movimento":                    # OPR-79: movimento de edição (texto na skill + clip demo)
        r["arquivos"] = {pasta.name: str(pasta)}
        if it["previa"].get("arquivo"):
            r["clip_demo"] = str(fisico(it["previa"]["arquivo"]))
        r["skills"] = it.get("skills", [])
        r["como_usar"] = ("Leia a regra do movimento no arquivo de 'onde' (é a skill de edição que manda: DNA, ritmo, "
                          "som) e aplique com o motor do estudio-video; o clip demo só mostra o efeito. Cite o código "
                          "no plano de cenas (peca: \"" + it["codigo"] + "\") para o Revisor conferir.")
    elif it["aba"] == "pagina":                       # OPR-84: ficha da biblioteca de páginas (01-Base/Paginas/Referencias)
        pv = it.get("previa", {})
        r["arquivos"] = {pasta.name: str(pasta)}
        for k in ("ficha", "secao", "faixa", "estrela", "licenca", "publico", "credito", "cuidado", "instalar",
                  "tambem_em", "apelidos"):
            if it.get(k) not in (None, "", []):
                r[k] = it[k]
        r["previa"] = str(fisico(pv["arquivo"])) if pv.get("arquivo") else ""
        r["previa_viva"] = str(fisico(pv["vivo"])) if pv.get("vivo") else ""
        r["como_usar"] = ("Leia a ficha inteira: o bloco 1 (Component.tsx) vai para components/ui/<slug>.tsx do projeto e o "
                          "bloco 2 (Usage.tsx) é a demo montada. Instale as 'dependencias' do frontmatter (shadcn:x = npx "
                          "shadcn@latest add x) e troque as imagens de demo (CDN do autor) pelas do cliente. A previa_viva "
                          "abre no navegador e mostra como a seção se mexe. Cite no comentário da seção: ficha: " + it["codigo"] +
                          ". Respeite o aviso de licença (publico: mestre = não vai para cofre de aluno).")
    elif pasta.is_file():
        r["arquivos"] = {pasta.name: str(pasta)}
        r["como_usar"] = "Leia a ficha inteira (o código está nela) antes de montar a seção; cite o código no comentário."
    else:
        r["arquivos"] = {p.name: str(p) for p in sorted(pasta.iterdir())[:20]} if pasta.is_dir() else {}
        r["como_usar"] = "Leia os arquivos da pasta antes de usar; cite o código no comentário."
    return r


PECAS_GITHUB = SKILLS / "edit-unleashed-linha-do-tempo" / "scripts" / "pecas_github.json"
BAIXAR = ".claude/skills/edit-unleashed-linha-do-tempo/scripts/baixar_peca.mjs"


def _pecas_para_baixar():
    """Caminhos lógicos (05-Midia/Banco-X/...) que o aluno recebe por download. Vazio se a lista não veio."""
    try:
        return {"05-Midia/" + k for k in json.loads(PECAS_GITHUB.read_text(encoding="utf-8"))["pecas"]}
    except (OSError, ValueError, KeyError, TypeError):
        return set()


_LISTA_DOWNLOAD = None


def _vem_por_download(it):
    global _LISTA_DOWNLOAD
    if _LISTA_DOWNLOAD is None:
        _LISTA_DOWNLOAD = _pecas_para_baixar()
    logicos = [x for x in ([it.get("onde")] + list(it.get("arquivos") or [])) if isinstance(x, str)]
    return any(x.rstrip("/") in _LISTA_DOWNLOAD for x in logicos)


def disponibilidade(r, it, lista):
    """Peça de banco que ainda não está neste computador: diz como trazer, em vez de devolver um caminho vazio."""
    logicos = [x for x in ([it.get("onde")] + list(it.get("arquivos") or [])) if isinstance(x, str)]
    faltam = list(dict.fromkeys(x.rstrip("/") for x in logicos if x.rstrip("/") in lista and not Path(caminhos.real(x, RAIZ)).exists()))
    if faltam:
        r["falta_baixar"] = True
        r["baixar"] = faltam
        r["como_baixar"] = ("Esta peça existe no banco do BLACK UNLEASHED e ainda não está neste computador. Baixe antes "
                            "de usar: node " + BAIXAR + " " + " ".join(f'"{x}"' for x in faltam) + " (usa o login do "
                            "GitHub da instalação e confere o arquivo). A Linha do Tempo do Edit Unleashed baixa sozinha. "
                            "Se o download falhar, diga o motivo ao dono e ofereça uma peça parecida que já esteja aqui.")
    return r


def cmd_busca(a):
    abas, _ = carrega()
    idx = todos(abas)
    bidx = {}
    if any(c.strip().strip("`").lower().startswith("banco:") or c.strip().strip("`").lower() not in idx for c in a.codigos):
        bidx = {it["codigo"]: it for it in bancos_itens()}       # OPR-83: os bancos de mídia (lidos na hora)
    para_baixar = _pecas_para_baixar()
    saida, falhou = [], False
    # OPR-84: código de ficha duplicada (mesmo Component.tsx em duas pastas) resolve para o item que ficou no cardápio
    apelido = {ap: it for it in idx.values() for ap in it.get("apelidos", [])}
    for cod in a.codigos:
        cod = cod.strip().strip("`").lower()
        if cod not in idx and cod.count(":") == 1 and cod.startswith("video:") and "video:peca:" + cod[6:] in idx:
            cod = "video:peca:" + cod[6:]               # OPR-75: o código antigo video:<peca> vira video:peca:<peca>
        if cod in idx:
            saida.append(disponibilidade(resolve(idx[cod]), idx[cod], para_baixar))
        elif cod in apelido:
            r = disponibilidade(resolve(apelido[cod]), apelido[cod], para_baixar)
            r["pedido_como"] = cod
            trocada = cod.startswith("video:") and apelido[cod]["onde"].startswith("05-Midia/")
            r["nota"] = (f"{cod} saiu do banco de mídia; quem entrou no lugar é {r['codigo']}. Use o arquivo de 'onde'." if trocada else
                         f"{cod} é a mesma peça de {r['codigo']} (ficha duplicada em outra pasta); use a ficha de 'onde'.")
            saida.append(r)
        elif cod in bidx:
            saida.append(bancos.resolve(bidx[cod]))
        else:
            falhou = True
            import difflib
            todos_cod = list(idx) + list(bidx)
            parecidos = difflib.get_close_matches(cod, todos_cod, n=5, cutoff=0.6) or [c for c in todos_cod if cod.split(":")[-1] in c][:5]
            erro = {"codigo": cod, "erro": "código não está em nenhum cardapio/itens.json", "parecidos": parecidos}
            if cod.startswith("pagina:") and not cod.startswith("pagina:movimento:"):
                erro["nota"] = ("Este código de página não está no índice. Veja os 'parecidos', os padrões do kit "
                                "(.claude/skills/pagina-foda/kit/) e os modelos prontos (01-Base/Paginas/Modelos/_INDICE.md).")
            saida.append(erro)
    print(json.dumps(saida if len(saida) > 1 else saida[0], ensure_ascii=False, indent=2))
    return 1 if falhou else 0


def cmd_lista(a):
    abas, _ = carrega()
    for aba, d in abas.items():
        if a.aba and aba != a.aba:
            continue
        print(f"## {d['titulo']} ({len(d['itens'])})")
        for it in d["itens"]:
            print(f"  {it['codigo']:<34} {it['nome']}  · {it['categoria']}")
    if a.aba in (None, "banco"):
        bi = bancos_itens()
        print(f"## Bancos de mídia ({len(bi)})")
        for it in bi:
            print(f"  {it['codigo']:<48} {it['nome'][:70]}  · {it['banco']}/{it['categoria']}")
    return 0


def cmd_valida(a):
    abas, problemas = carrega()
    for aba, d in abas.items():
        print(f"  {d['titulo']}: {len(d['itens'])} itens")
    bi = bancos_itens()
    vistos = set(todos(abas))
    ainda_no_banco = {it["codigo"] for it in bi} - vistos   # peça trocada que este computador ainda tem: o apelido dela não é repetição
    for it in bi:                                     # OPR-83: bancos de mídia
        if not CODIGO_RE.match(it["codigo"]):
            problemas.append(f"banco: código '{it['codigo']}' fora do padrão")
        if it["codigo"] in vistos:
            problemas.append(f"banco: código '{it['codigo']}' repetido")
        vistos.add(it["codigo"])
        if not fisico(it["onde"]).exists():
            problemas.append(f"banco: {it['codigo']} aponta para '{it['onde']}', que não existe")
    for d in abas.values():                           # OPR-84: apelidos (fichas duplicadas) e a prévia viva
        for it in d["itens"]:
            for ap in it.get("apelidos", []):
                if (ap in vistos and ap not in ainda_no_banco) or not CODIGO_RE.match(ap):
                    problemas.append(f"apelido '{ap}' de {it['codigo']} repetido ou fora do padrão")
                vistos.add(ap)
            vv = (it.get("previa") or {}).get("vivo")
            if vv and not fisico(vv).exists():
                problemas.append(f"{it['codigo']}: prévia viva '{vv}' não existe")
    por = {}
    for it in bi:
        por[it["banco"]] = por.get(it["banco"], 0) + 1
    print("  Bancos de mídia: " + (", ".join(f"{k} {v}" for k, v in por.items()) or "nenhum banco achado"))
    import publicar                                   # OPR-144: o pacote da área do aluno, se já foi gerado
    pp = publicar.valida_pacote(sys.modules[__name__])
    if pp is not None:
        print(f"  Pacote publicado (01-Base/Cardapio/publicar): {'ok' if not pp else f'{len(pp)} problema(s)'}")
        problemas += [f"publicar: {p}" for p in pp]
    if problemas:
        print("✗ problemas:\n  " + "\n  ".join(problemas))
        return 1
    print("✓ itens.json ok (códigos únicos, no padrão, caminhos existem)")
    return 0


# ---------------------------------------------------------------- gerar
def acha_marca(arg):
    if arg:
        p = Path(arg).expanduser()
        if not p.is_absolute():
            p = (Path.cwd() / p) if (Path.cwd() / p).exists() else RAIZ / p
        if not p.exists():
            sys.exit(f"✗ marca não achada: {arg}")
        return p
    for c in [RAIZ / "01-Base" / "Marca" / "marca.json", *sorted(RAIZ.glob("02-Projetos/*/Marca/marca.json")),
              *sorted(RAIZ.glob("02-Projetos/*/_" + "Identidade/marca.json")),   # cofre de antes da estrutura nova,
              EFEITOS / "exemplos" / "marca-black-unleashed.json"]:
        if c.exists():
            return c
    sys.exit("✗ nenhuma marca.json achada: passe --marca <arquivo>")


def data_uri(p):
    p = Path(p)
    mime = mimetypes.guess_type(p.name)[0] or {"ttf": "font/ttf", "otf": "font/otf", "woff2": "font/woff2",
                                                 "woff": "font/woff", "webm": "video/webm"}.get(p.suffix[1:], "application/octet-stream")
    if p.suffix == ".ttf":
        mime = "font/ttf"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def midia_de_ensaio():
    """A mídia neutra de ensaio do estudio-video (bruto desenhado, prints, b-roll), num cache só nosso."""
    sys.path.insert(0, str(EFEITOS / "_base"))
    import teste  # noqa: E402  (estudio-video/efeitos/_base/teste.py)
    CACHE = cache()                                     # OPR-148: na gêmea, nunca no cofre
    CACHE.mkdir(parents=True, exist_ok=True)
    try:
        bruto = teste.acha_bruto_ensaio()
    except SystemExit:
        bruto, _ = teste.ensaio(CACHE / "_bruto")          # sem o bruto da skill: desenha um com ffmpeg
    mapa = teste.midia_lote1(CACHE, bruto)
    mapa.setdefault("$REFEITO", mapa["$BRUTO"])            # transformacao: a versão por IA é paga; a prévia repete
    return teste, mapa


def video_vira_imagem(html, proj):
    """OPR-71 (volta do OPR-128): na prévia, cada <video> da peça vira uma imagem animada (APNG 480p, 3 s, em loop) com
    o mesmo id, classe e estilo; a peça continua animando o elemento (escala, opacidade, recuo). Com <video> dentro da
    iframe, o Chrome headless às vezes não junta a camada de vídeo ao print (buraco transparente ou iframe sem pintar)
    e o cartão saía vazio; a imagem é pintada junto com o resto da página. Só a prévia muda: a peça do estudio-video
    continua com <video>."""
    def troca(mm):
        tag = mm.group(1)
        src = re.search(r'src="(assets/[^"]+\.(?:mp4|webm|mov))"', tag)
        if not src:
            return mm.group(0)
        k = src.group(1) + ".previa.png"
        if not (proj / k).exists():
            r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-t", "3", "-i", str(proj / src.group(1)),
                                "-vf", "fps=15,scale=480:-2:flags=lanczos", "-plays", "0", "-f", "apng", str(proj / k)])
            if r.returncode or not (proj / k).exists():
                return mm.group(0)
        estilo = "position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"
        st = re.search(r' style="([^"]*)"', tag)
        tag = re.sub(r' style="[^"]*"', "", tag)
        tag = re.sub(r"\s(?:muted|playsinline|autoplay|loop|controls)(?=[\s>])", "", tag)
        tag = tag.replace(src.group(0), f'src="{k}"').replace("<video", "<img", 1)
        return tag[:-1] + f' alt="" style="{estilo};{st.group(1) if st else ""}">'
    return re.sub(r"(<video\b[^>]*>)\s*</video>", troca, html)


def monta_pecas(itens, marca):
    """Monta as peças de vídeo na marca e devolve {codigo: html} + {chave_asset: data_uri} + vendor + fontes."""
    pecas_itens = [it for it in itens if it["previa"].get("tipo") == "peca-html"]
    if not pecas_itens:
        return {}, {}, {}, ""
    if not shutil.which("ffmpeg"):
        sys.exit("✗ o gerador precisa do ffmpeg para a mídia das prévias (brew install ffmpeg)")
    teste, mapa = midia_de_ensaio()
    import montar  # noqa: E402
    proj = cache() / "projeto"
    # o projeto de cache é reaproveitado: o montador regrava cada cena (uma pasta por peça), nada é apagado
    pecas, assets = {}, {}
    ref = re.compile(r"assets/[A-Za-z0-9_./-]+\.(?:ttf|otf|woff2?|mp4|webm|mov|jpe?g|png|svg|gif)")
    for it in pecas_itens:
        chave = it["previa"].get("peca") or it["codigo"].rsplit(":", 1)[1]
        p = teste.troca(json.loads((EFEITOS / chave / "parametros.json").read_text(encoding="utf-8")), mapa)
        if p.get("rosto", "$ROSTO") == "$ROSTO":
            p["rosto"] = teste.ROSTO_ENSAIO
        p.setdefault("area", AREA_PREVIA)              # prévia: a peça ocupa a tela (no vídeo real, o layout decide)
        cid = "c_" + chave.replace("-", "_").replace("/", "_")   # OPR-110: chave pode ser legendas/<estilo>
        try:
            arq = montar.monta(chave, p, marca, proj, cid)
        except SystemExit as e:
            print(f"  ✗ {it['codigo']}: não montou ({e}); fica sem prévia")
            continue
        html = arq.read_text(encoding="utf-8")
        m = re.search(r"<template>(.*)</template>", html, re.S)
        html = m.group(1) if m else html
        html = video_vira_imagem(html, proj)

        def troca_ref(mm):
            k = mm.group(0)
            if k not in assets and (proj / k).exists():
                assets[k] = data_uri(proj / k)
            return f"@@A:{k}@@"
        pecas[it["codigo"]] = {"html": ref.sub(troca_ref, html), "id": cid}
        print(f"  ✓ {it['codigo']}")
    vendor = {"gsap": (proj / "assets/vendor/gsap.min.js").read_text(encoding="utf-8"),
              "fx": (proj / "assets/vendor/fx-base.js").read_text(encoding="utf-8")}
    # As @font-face da marca (as mesmas das peças) também servem para o próprio cardápio.
    fontes = ""
    um = next(iter(pecas.values()), None)
    if um:
        fontes = "\n".join(dict.fromkeys(re.findall(r"@font-face\s*\{[^}]*\}", um["html"])))
    return pecas, assets, vendor, fontes


def luminancia(h):
    h = h.lstrip("#")[:6]
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def tema(marca):
    c = marca.get("cores", {})
    f = marca.get("fontes", {})
    bg = c.get("bg", "#111111")
    claro = luminancia(bg) > 0.4
    dest = c.get("destaque", "#FF4D1F")
    return {
        "bg": bg, "bg2": c.get("bg2", bg), "panel": c.get("panel", "#1c1c1c"), "panel2": c.get("panel2", c.get("panel", "#242424")),
        "line": c.get("line", "#333333"), "line2": c.get("line2", c.get("line", "#444444")), "ink": c.get("ink", "#f5f5f5"),
        "ink2": c.get("ink2", c.get("ink", "#dddddd")), "dim": c.get("dim", "#999999"), "destaque": dest,
        "sobre_destaque": "#111111" if luminancia(dest) > 0.3 else "#ffffff",
        "numero": c.get("numero", dest), "claro": claro,
        "f_titulo": (f.get("titulo") or {}).get("familia", "system-ui"),
        "w_titulo": (f.get("titulo") or {}).get("peso", 800),
        "f_apoio": (f.get("apoio") or {}).get("familia", "system-ui"),
        "f_rotulo": (f.get("rotulo") or f.get("apoio") or {}).get("familia", "ui-monospace"),
        "raio": (marca.get("forma") or {}).get("raio", 16),
    }


def cmd_gerar(a):
    if not getattr(a, "legado", False):                # OPR-183: desenho v2 é o padrão; --legado gera o antigo
        import cardapio_v2
        return cardapio_v2.cmd_gerar(sys.modules[__name__], a)
    abas, problemas = carrega()
    for p in problemas:
        print("  ! " + p)
    marca_p = acha_marca(a.marca)
    marca = json.loads(marca_p.read_text(encoding="utf-8"))
    print(f"• marca: {marca.get('nome', '?')} ({marca_p})")
    itens = [it for d in abas.values() for it in d["itens"]]
    pecas, assets, vendor, fontes = monta_pecas(itens, marca)
    saida = Path(a.saida).expanduser() if a.saida else RAIZ / "01-Base" / "Cardapio" / "Cardapio.html"
    if not saida.is_absolute():
        saida = RAIZ / saida
    for it in itens:                                   # prévias que já vêm prontas (screenshot, clip curto)
        pv = it["previa"]
        if pv.get("externo"):                          # OPR-76: arquivo ao lado, não embutido (centenas de itens)
            for k, dest in (("arquivo", "url"), ("capa", "capa_url"), ("antes", "antes_url"), ("onda", "onda_url"),  # OPR-77
                            ("vivo", "vivo_url")):     # OPR-84: HTML vivo da ficha de página
                if pv.get(k) and fisico(pv[k]).exists():   # OPR-148: a prévia pode estar na gêmea
                    pv[dest] = urllib.parse.quote(os.path.relpath(fisico(pv[k]), saida.parent).replace(os.sep, "/"))
            continue
        if pv.get("tipo") in ("imagem", "video") and pv.get("arquivo") and fisico(pv["arquivo"]).exists():
            k = "arq:" + pv["arquivo"]
            assets.setdefault(k, data_uri(fisico(pv["arquivo"])))
            pv["asset"] = k
    T = tema(marca)
    resumo_bancos = []
    if not a.sem_bancos:                               # OPR-83: páginas dos bancos ao lado (não cabem neste HTML)
        saida_b = (Path(a.saida).expanduser().resolve().parent / "Bancos") if a.saida else None
        resumo_bancos, _ = bancos.gera(RAIZ, T, marca.get("nome", ""), saida_b,
                                       relativo_a=saida.parent)   # sem --saida: Bancos na gêmea (OPR-148)
    dados = {
        "marca": marca.get("nome", ""), "gerado": f"{datetime.datetime.now():%d/%m/%Y %H:%M}",
        "abas": [{"id": k, "titulo": abas[k]["titulo"], "categorias": abas[k]["categorias"],
                  "itens": [{x: it.get(x) for x in ("codigo", "nome", "categoria", "o_que_faz", "quando_usar", "estado",
                                                     "aviso", "previa", "onde", "nivel", "subaba", "estrela", "secao", "ver_tambem")} for it in abas[k]["itens"]]}
                 for k, _ in ABAS],
        "pecas": pecas, "assets": assets, "vendor": vendor, "fontes": fontes, "bancos": resumo_bancos,
    }
    js = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")
    html = MODELO
    for k, v in T.items():
        html = html.replace(f"%%{k}%%", str(v))
    html = html.replace("%%DADOS%%", js).replace("%%MARCA%%", esc(marca.get("nome", "")))
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():                                  # nunca apaga: a versão anterior vai para _backup/
        bk = caminhos.pesado(saida.parent / "_backup", RAIZ)   # OPR-148: dentro do cofre, o _backup mora na gêmea
        bk.mkdir(parents=True, exist_ok=True)
        shutil.copy2(saida, bk / f"{saida.stem}-{datetime.datetime.fromtimestamp(saida.stat().st_mtime):%Y%m%d-%H%M%S}.html")
    saida.write_text(html, encoding="utf-8")
    n = sum(len(d["itens"]) for d in abas.values())
    print(f"✓ {saida}  ({n} itens, {len(pecas)} prévias rodando, {saida.stat().st_size / 1e6:.1f} MB)")
    if a.abrir:
        subprocess.run(["open", str(saida)])
    return 0


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def bancos_itens():
    return bancos.itens(RAIZ)[0]


sys.path.insert(0, str(AQUI))
import bancos  # noqa: E402  (OPR-83: bancos de mídia)

MODELO = (AQUI / "modelo.html").read_text(encoding="utf-8") if (AQUI / "modelo.html").exists() else ""


def main():
    ap = argparse.ArgumentParser(description="Cardápio visual das skills")
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar")
    g.add_argument("--marca")
    g.add_argument("--saida")
    g.add_argument("--abrir", action="store_true")
    g.add_argument("--sem-bancos", action="store_true", help="(legado) não gera as páginas dos bancos de mídia")
    g.add_argument("--legado", action="store_true", help="gera o Cardapio.html antigo (abas Vídeo/Página/Movimentos, prévias embutidas)")
    v2p = sub.add_parser("v2", help="OPR-183: junta o mapeamento v2 ao catalogo.json do publicar (campos novos; os antigos ficam)")
    v2p.add_argument("--catalogo", help="catalogo.json (padrão: o do publicar, na gêmea)")
    b = sub.add_parser("busca")
    b.add_argument("codigos", nargs="+")
    li = sub.add_parser("lista")
    li.add_argument("--aba", choices=[k for k, _ in ABAS] + ["banco"])
    sub.add_parser("valida")
    pu = sub.add_parser("publicar", help="catalogo.json + miniaturas leves para a área do aluno (OPR-144; não sobe nada)")
    pu.add_argument("--saida", help="pasta de saída (padrão: 01-Base/Cardapio/publicar, que mora na gêmea)")
    pu.add_argument("--sem-render", action="store_true", help="não renderiza as peças HTML (usa o render que já existe)")
    pu.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    if a.cmd == "publicar":                           # OPR-144: módulo à parte (publicar.py), gerar fica igual
        import publicar
        rc = publicar.cmd_publicar(sys.modules[__name__], a)
        if not rc:                                    # OPR-183: o catálogo já sai com os campos do v2 (macro, sub, banco, formato…)
            import cardapio_v2
            cardapio_v2.cmd_v2(sys.modules[__name__], argparse.Namespace(catalogo=str(Path(a.saida).expanduser() / "catalogo.json") if a.saida else None))
        sys.exit(rc)
    if a.cmd == "v2":
        import cardapio_v2
        sys.exit(cardapio_v2.cmd_v2(sys.modules[__name__], a))
    sys.exit({"gerar": cmd_gerar, "busca": cmd_busca, "lista": cmd_lista, "valida": cmd_valida}[a.cmd](a))


if __name__ == "__main__":
    main()
