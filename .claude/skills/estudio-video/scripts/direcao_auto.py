"""Direção AUTOMÁTICA de criativo (lote): cumpre o padrão de densidade sem um arquivo de direção por vídeo.

Uso:  PY direcao_auto.py <projeto> [--marca <marca.json>] [--paleta ouro|acido|gelo] [--com-atras]
Cores e fontes: do marca.json do cliente (--marca, ou <projeto>/marca.json, ou o da pasta de cima). Sem marca.json, a paleta de
fábrica (--paleta, padrão ouro) e as fontes de fábrica, com aviso. --paleta dada à mão vence as cores da marca.
Pré-requisitos do projeto (o lote já faz): corte.mp4, palavras_corte.json, rosto.json e plano_resolvido.json (montar.py --so-preparar).

O que faz (só com palavras DITAS; nada inventado): a cada ~2,4 s entra uma peça nova, em rodízio:
  marca-texto na palavra forte · chip com ícone · número que conta (se a fala tem número) · cartão de notificação com um trecho ·
  título na fonte da marca (em serifa itálica só no DNA Editorial) · gráfico de barras (só se a fala tem número; senão uma etiqueta) ·
  laço de recorrência · corte de vidro de vez em quando. O texto de cada peça é um trecho com sentido: não termina em artigo nem
  preposição e não atravessa a pontuação;
punch-in seco nas palavras de ênfase; legenda palavra a palavra que some quando o grafismo repete a palavra; som do Banco-Premium por
peça, CASADO com o que entra na tela (chip e cartão = HUD de interface, punch-in = zoom de lente, número = dinheiro,
gráfico = subida, corte de vidro = glitch, texto atrás = impacto), cada um pelo rodízio do som.py (nenhum som repete no vídeo);
com --com-atras, uma frase forte atrás da pessoa na abertura (RVM só nessa janela).
É a direção BASE do lote; peça de vitrine ganha direção manual (exemplo: direcao_eiffel.py) por cima do mesmo `direcao.py`.
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import direcao as D  # noqa: E402
from direcao import W, add, cue, cor, desenhador, ease_out, lin, entra_sai, w  # noqa: E402

PALETAS = {
    "ouro": {"tinta": (10, 9, 7), "acento": (255, 200, 61), "gelo": (245, 240, 230), "alerta": (255, 95, 60)},
    "acido": {"tinta": (11, 11, 16), "acento": (212, 255, 58), "gelo": (243, 243, 238), "alerta": (255, 61, 61)},
    "gelo": {"tinta": (8, 14, 26), "acento": (90, 200, 255), "gelo": (240, 246, 255), "alerta": (255, 110, 90)},
}
ICONES = ["ic_check", "ic_estrela", "ic_play", "ic_seta_cima", "ic_moeda", "ic_ponto"]
VAZIAS = {"o", "a", "os", "as", "um", "uma", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "por", "pra", "para", "com", "sem", "que",
          "e", "é", "ou", "se", "mas", "eu", "você", "voce", "tu", "ele", "ela", "isso", "isto", "esse", "essa", "ao", "aos", "já", "ja", "tá", "ta",
          "não", "nao", "mais", "muito", "tem", "vai", "foi", "ser", "são", "sao", "está", "esta", "como", "quando", "aqui", "aí", "ai", "né", "ne"}


def norm(x):
    return re.sub(r"[^\wà-ÿ%$]", "", x.lower())


def palavras_fortes(pal):
    """[(índice, palavra)] de palavras de conteúdo (4+ letras, fora das vazias) ou número."""
    out = []
    for i, p in enumerate(pal):
        n = norm(p["w"])
        if n.isdigit() or (len(n) >= 5 and n not in VAZIAS):
            out.append(i)
    return out


# palavra que não fecha um trecho de tela: as vazias e mais possessivos, demonstrativos e preposições longas
NAO_FECHA = VAZIAS | {"seu", "sua", "seus", "suas", "meu", "minha", "meus", "minhas", "nosso", "nossa", "nossos", "nossas", "teu", "tua",
                      "este", "estes", "estas", "esses", "essas", "aquele", "aquela", "cada", "todo", "toda", "todos", "todas", "qual",
                      "onde", "pelo", "pela", "pelos", "pelas", "num", "numa", "à", "às", "até", "ate", "sobre", "entre", "desde", "só", "so",
                      "pro", "pra", "pros", "pras", "te", "me", "lhe", "lhes", "nos", "vos", "lo", "la", "há", "ha", "vou", "vamos", "pode", "quer",
                      "nem", "também", "tambem", "porque", "pois", "quem", "cujo", "cuja", "dele", "dela", "deles", "delas", "nele", "nela"}
FIM_DE_FRASE = re.compile(r"[.,;:!?…]\W*$")


def trecho(pal, i, n=3):
    """Até n palavras a partir da i, com sentido: para na pontuação, e se terminar em artigo ou preposição estica até a palavra
    de conteúdo seguinte (até 2 a mais); sem ela, corta as palavras vazias do fim. Nunca devolve só palavra vazia."""
    def limpa(p):
        return re.sub(r"[.,;:!?…\"“”]", "", p["w"])

    fim = i
    while fim < len(pal) - 1 and fim - i + 1 < n and not FIM_DE_FRASE.search(pal[fim]["w"]):
        fim += 1
    estica = 0
    while norm(pal[fim]["w"]) in NAO_FECHA and estica < 2 and fim < len(pal) - 1 and not FIM_DE_FRASE.search(pal[fim]["w"]):
        fim += 1
        estica += 1
    while fim > i and norm(pal[fim]["w"]) in NAO_FECHA:
        fim -= 1
    return " ".join(x for x in (limpa(p) for p in pal[i:fim + 1]) if x)


def tem_numero(pal):
    return any(re.search(r"\d", p["w"]) for p in pal)


def marca_do_projeto(proj, arquivo=None):
    """(paleta, fontes, nome, degradê) do marca.json do cliente, ou None. Formato: efeitos/marca.schema.json."""
    import json
    cand = [Path(arquivo).expanduser()] if arquivo else [Path(proj) / "marca.json", Path(proj).parent / "marca.json"]
    arq = next((c for c in cand if c.is_file()), None)
    if not arq:
        if arquivo:
            sys.exit(f"✖ não achei a marca: {arquivo}")
        return None
    m = json.loads(arq.read_text(encoding="utf-8"))
    c, f = m.get("cores") or {}, m.get("fontes") or {}
    rgb = lambda h: tuple(int(str(h).lstrip("#")[k:k + 2], 16) for k in (0, 2, 4))   # noqa: E731
    try:
        paleta = {"tinta": rgb(c["bg"]), "acento": rgb(c["destaque"]), "gelo": rgb(c["ink"]), "alerta": rgb(c.get("numero") or c["destaque"])}
    except (KeyError, ValueError) as e:
        sys.exit(f"✖ {arq}: falta ou está errada a cor {e} (obrigatórias: bg, ink, destaque, em #RRGGBB)")
    fontes = {}
    for chave, papel in (("disp", "titulo"), ("cond", "apoio")):
        fam = (f.get(papel) or {}).get("familia")
        achada = D.fonte_da_familia(fam, int((f.get(papel) or {}).get("peso") or 800)) if fam else None
        if achada:
            fontes[chave] = achada
        elif fam:
            print(f"⚠ a fonte {fam} ({papel}) da marca não vem na skill (fontes/): uso a de fábrica nesse papel")
    deg = [x for x in (c.get("degrade_destaque") or []) if x] or [c.get("numero") or c["destaque"], c["destaque"]]
    return paleta, fontes, m.get("nome") or arq.name, deg


def monta_cena():
    D.ELS.clear(); D.CUES.clear(); D.EVENTOS.clear(); D.EXTRAS.clear(); D.LEG.clear()
    E = D.ESTADO
    pal = E["palavras"]
    dur = E["dur"]
    AC, GE, TI = cor("acento"), cor("gelo"), cor("tinta")
    dados = E["dados"]
    fortes = palavras_fortes(pal)

    # --- escolha das batidas: uma a cada ~2,4 s, na palavra forte mais próxima do cursor
    # (o texto atrás da pessoa abre o vídeo: a primeira batida vem logo depois dele, não 2,4 s depois de batidas descartadas)
    atras_ate = (max(0.4, pal[fortes[0]]["ini"] - 0.1) + 2.0) if (E.get("com_atras") and fortes) else 0.0
    medias = {i for i, p in enumerate(pal) if len(norm(p["w"])) >= 4 and norm(p["w"]) not in VAZIAS}
    batidas, cursor, usadas = [], max(0.4, atras_ate), set()
    while cursor < dur - 1.2:
        cand = [i for i in fortes if pal[i]["ini"] >= cursor and i not in usadas]
        if not cand:
            break
        i = cand[0]
        if pal[i]["ini"] > cursor + 0.6:                 # palavra forte longe (fala longa): pega uma média antes, sem estourar o vão
            alt = [j for j in sorted(medias) if cursor <= pal[j]["ini"] < pal[i]["ini"] and j not in usadas]
            i = alt[0] if alt else i
        t0 = max(cursor, pal[i]["ini"] - 0.05)
        if t0 > dur - 1.2:
            break
        batidas.append((t0, i))
        usadas.add(i)
        cursor = t0 + 2.4
    # câmera: punch-in seco em cada palavra de ênfase
    dados["camera"]["aproxima"] = [{"t": t0 + 0.05, "nivel": 1.10, "dura": 0.9, "volta": 0.3} for k, (t0, i) in enumerate(batidas) if k % 2 == 0]

    batidas = [(t0, i) for (t0, i) in batidas if t0 >= atras_ate or t0 < 0.3]
    # fala longa (criativo de 45 s a 1 min 12 s): vão maior que 2,9 s ganha uma batida na palavra do meio (o portão trava em 3,2 s)
    inicio = (max(0.4, pal[fortes[0]]["ini"] - 0.1),) if atras_ate else ()
    for _ in range(3):
        marcos = sorted([*inicio, *(t for t, _ in batidas), dur])   # o portão mede até o fim do vídeo, não até dur - 1
        novas = []
        for a, b in zip(marcos, marcos[1:]):
            if b - a > 2.9:
                meio = (a + min(b, dur - 1.2)) / 2
                faixa = [j for j in range(len(pal)) if j not in usadas and a + 1.0 <= pal[j]["ini"] <= min(b - 1.0, dur - 1.2)]
                livres = [j for j in faixa if j in medias] or [j for j in faixa if len(norm(pal[j]["w"])) >= 3]
                if livres:
                    j = min(livres, key=lambda j: abs(pal[j]["ini"] - meio))
                    novas.append((max(a + 1.0, pal[j]["ini"] - 0.05), j)); usadas.add(j)
        if not novas:
            break
        batidas = sorted(batidas + novas)

    # serifa itálica só no DNA Editorial (no Impacto ela é proibida); gráfico só quando a fala traz número
    titulo = "titulo_serif" if E.get("dna") == "editorial" else "titulo"
    tipos = ["marca_texto", "chip_icone", "cartao", titulo, "numero_ou_grafico" if tem_numero(pal) else "tag", "chip_icone", "marca_texto", "laco"]
    fim_prev = 0.0
    com_punch = {round(a["t"] - 0.05, 3) for a in dados["camera"]["aproxima"]}
    for k, (t0, i) in enumerate(batidas):
        leve = "zoom" if round(t0, 3) in com_punch else "whoosh"   # peça de som leve na batida do punch-in: o zoom de lente casa com a câmera
        t1 = min(dur - 0.2, t0 + 2.2)
        palavra = re.sub(r"[.,;:!?…]", "", pal[i]["w"]).upper()
        tipo = tipos[k % len(tipos)]
        numero = norm(pal[i]["w"]).isdigit()
        if numero:
            tipo = "numero"
        if tipo == "marca_texto":
            img = D.cabe(D.destaque(palavra if len(palavra) < 14 else trecho(pal, i, 2).upper(), 130, fg=TI, bg="acento", fonte="disp"))
            D.coloca(img, t0, t1, 300, "marca_texto", palavra, ymin=250, dy=50)
            cue(t0 - 0.06, None, "medio", tipo="impacto" if k % 3 == 0 else leve)
        elif tipo == "chip_icone":
            ic = getattr(D, ICONES[k % len(ICONES)])
            img = D.cabe(D.chip(trecho(pal, i, 2).upper(), 74, fg=TI, bg="acento", icone=ic, padx=32, pady=16))
            D.coloca(img, t0, t1, 290, "chip_icone", palavra, ymin=250, dx=-60, dy=0)
            cue(t0, None, "medio", tipo="hud")
        elif tipo == "cartao":
            img = D.cabe(D.notif(trecho(pal, i, 3).capitalize(), "agora"))
            D.coloca(img, t0, t1, 280, "cartao_notificacao", palavra, ymin=250, dy=-70)
            cue(t0, None, "medio", tipo="notificacao")
        elif tipo == "titulo_serif":
            img = D.cabe(D.texto(trecho(pal, i, 3).lower(), D.F("serif"), 120, fill=GE, stroke=3, stroke_fill=TI, sombra=True))
            D.coloca(img, t0, t1, 290, "titulo_serif", palavra, ymin=250)
            cue(t0, None, "baixo", tipo="troca" if leve == "whoosh" else leve)
        elif tipo == "titulo":
            img = D.cabe(D.texto(trecho(pal, i, 3).upper(), D.F("disp"), 124, fill=GE, stroke=3, stroke_fill=TI, sombra=True))
            D.coloca(img, t0, t1, 290, "titulo", palavra, ymin=250)
            cue(t0, None, "baixo", tipo="troca" if leve == "whoosh" else leve)
        elif tipo == "tag":
            img = D.cabe(D.chip(trecho(pal, i, 2).upper(), 64, fg=GE, bg="tinta", borda="acento", padx=30, pady=14))
            D.coloca(img, t0, t1, 300, "tag", palavra, ymin=250, dx=60, dy=0)
            cue(t0, None, "baixo", tipo=leve)
        elif tipo == "laco":
            loop = D.desenha_loop(260, AC, espessura=24)

            def f_loop(t, t0=t0, t1=t1):
                if t < t0 or t > t1:
                    return None
                u = lin(t, t0, t0 + 0.3)
                v = 1 - lin(t, t1 - 0.2, t1)
                return ((W - 260) / 2, 280, min(1, u * 3) * v, 0.5 + 0.5 * D.ease_back(u), 1.0, -((t - t0) * 140) % 360)
            add(loop, f_loop, "icone_animado", t0, t1, "laço")
            cue(t0, None, "medio", tipo=leve)
        elif tipo == "numero":
            alvo = int(norm(pal[i]["w"]))
            alvo = alvo if alvo <= 100000 else 100

            def f_num(cv, t, n, t0=t0, t1=t1, alvo=alvo):
                if t < t0 or t > t1:
                    return
                u = ease_out(lin(t, t0, t0 + 0.8))
                v = min(1.0, lin(t, t0, t0 + 0.2) * 3) * (1 - lin(t, t1 - 0.2, t1))
                big = D.texto(str(int(round(alvo * u))), D.F("disp"), 380, fill=AC, sombra=True)
                D.paste(cv, big, (W - big.width) / 2, 230, v)
            desenhador(f_num, "numero_animado", t0, t1, str(alvo))
            cue(t0, None, "destaque", tipo="dinheiro")
        else:  # numero_ou_grafico
            def f_bar(cv, t, n, t0=t0, t1=t1):
                if t < t0 or t > t1:
                    return
                u = lin(t, t0, t0 + 1.1)
                v = min(1.0, lin(t, t0, t0 + 0.2) * 3) * (1 - lin(t, t1 - 0.15, t1))
                D.paste(cv, D.barras_alta(520, 280, 8, AC, u), (W - 520) / 2, 280, v)
            desenhador(f_bar, "grafico_animado", t0, t1, "barras")
            cue(t0, None, "medio", tipo="subida")
        if k % 5 == 4 and t0 > 3.0:                                # corte de vidro de vez em quando
            a0 = t0 - 0.3

            def f_vidro(cv, t, n, a0=a0):
                if not (a0 <= t <= a0 + 0.22):
                    return
                import numpy as np
                from PIL import ImageDraw
                u = lin(t, a0, a0 + 0.22)
                dd = ImageDraw.Draw(cv)
                rng = np.random.default_rng(n)
                for _ in range(6):
                    yy = int(rng.uniform(240, 1500)); hh = int(rng.uniform(8, 36))
                    dd.rectangle((0, yy, W, yy + hh), fill=((AC if rng.uniform() > 0.5 else GE) + (int(160 * (1 - u)),)))
            desenhador(f_vidro, "transicao_vidro", a0, a0 + 0.22, "corte de vidro")
            cue(a0, None, "medio", tipo="glitch")
        fim_prev = t1

    # texto atrás da pessoa na abertura (opcional: custa um recorte RVM de ~2 s)
    if E.get("com_atras") and fortes:
        i = fortes[0]
        t0 = max(0.4, pal[i]["ini"] - 0.1)
        palavra = re.sub(r"[.,;:!?…]", "", pal[i]["w"]).upper()
        D.atras({"tipo": "camada_atras", "de": round(t0, 2), "ate": round(min(dur - 0.5, t0 + 2.0), 2), "altura": 1100, "veu": False, "fade_s": 0.15,
                 "fonte": "BebasNeue", "linhas": [{"texto": palavra[:12], "topo": 300, "tam": 330, "gradiente": E.get("degrade") or ["#FFE08A", "#FFC83D", "#FF9F1C"], "espaco": 6,
                                                  "stagger": 0.05, "atraso": 0.0}]})
        cue(t0 + 0.05, None, "destaque", forcar=True, tipo="impacto")

    # legenda palavra a palavra (some onde um grafismo repete a palavra: janelas das batidas de marca-texto)
    esconde = [(t0, min(dur, t0 + 1.0)) for k, (t0, i) in enumerate(batidas) if tipos[k % len(tipos)] == "marca_texto"]
    D.prepara_legenda(esconde=esconde, tam=66, fonte="cond", on=AC, off=GE)


def main():
    proj = Path(sys.argv[1]).resolve()
    opt = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None   # noqa: E731
    paleta, fontes, degrade = PALETAS["ouro"], {"disp": "Bebas", "cond": "Barlow", "serif": "Serif"}, None
    marca = marca_do_projeto(proj, opt("--marca"))
    if marca:
        paleta, da_marca, nome, degrade = marca
        fontes.update(da_marca)
        print(f"· marca {nome}: cores e fontes do marca.json")
    else:
        print("⚠ sem marca.json (no projeto, na pasta de cima ou em --marca): o vídeo sai com a paleta e as fontes de fábrica. "
              "Para sair na marca do cliente, crie o marca.json (efeitos/marca.schema.json) e rode de novo.")
    if opt("--paleta"):
        paleta = PALETAS[opt("--paleta")]
    D.inicia(proj, paleta, fontes, trilha=_trilha(proj), abaixo_db=21, projeto_py=__file__,
             grade="eq=contrast=1.05:saturation=1.08,vignette=angle=PI/6,noise=alls=2:allf=t")
    D.ESTADO["degrade"] = degrade
    try:
        from protocolo import dna_do_projeto
        D.ESTADO["dna"] = dna_do_projeto(proj)
    except Exception:  # noqa: BLE001
        D.ESTADO["dna"] = None
    D.ESTADO["com_atras"] = "--com-atras" in sys.argv and __import__("recorte_env").tem_recorte()
    D.rodar()


def _trilha(proj):
    import json
    p = proj / "plano.json"
    try:
        return json.loads(p.read_text())["som"]["trilha"]
    except Exception:  # noqa: BLE001
        return "holizna-bouncing"


if __name__ == "__main__":
    main()
