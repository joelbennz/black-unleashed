"""Som: trilha medida contra a voz e um som do banco em cada peça, com o pico no quadro do movimento.

Os movimentos vêm dos cues que as cenas registram (M.cue) no instante exato do impacto (um por peça; itens de lista em
sequência); o montar.py exporta <projeto>/saida/cues.json. Cada tipo usa um som do Banco-Estudio (catalogo/sons.json,
achado pelo _Sistema/config.md do cofre); só o que faltar no banco é sintetizado (motor/sound.py, kit Motion Studio, MIT).

Regras (Onda 5 · T15–T17):
  · pico no quadro: o som começa no instante do evento menos o ponto forte (primeiro bloco de 5 ms a 1 dB do máximo),
    e o maior desvio entre o pico e o evento é medido e impresso (meta: menos de 1 quadro);
  · densidade: pelo menos 0,65 s entre dois sons; na colisão fica o forçado, depois o de classe mais forte, depois o
    mais cedo; itens da mesma sequência ("seq") nunca caem. Sem peças, no máximo o maior entre 5 e duração ÷ 15 sons;
  · regra da casa (scripts/regra_som.py, antes e depois da densidade): pop não acompanha toda peça (entrada de
    chip, lista e cartão sem som), sequência com um som só, teto de 8 a 22 sons, arquivo no máximo 2x, ui-interface-* fora;
  · nível pelo pico, com a voz em -14 LUFS: destaque -12 dBFS (no máximo 1 a cada 6 s; o seguinte desce para médio),
    médio -15, pequeno -18, baixo -20; a cauda é cortada 0,8 s depois do pico, com fade;
  · trilha 22 dB abaixo da voz em LUFS integrado, medida JÁ com o abaixamento (até 3 passadas, erro de até 0,3 dB);
    abaixamento guiado pela voz de no máximo 8 dB (ataque 15 ms, soltura 350 ms); trilha mais curta que o vídeo
    repete com crossfade de 1 s; começa no "enche aos" do catálogo (o segundo em que a música fica cheia).

Chamado pelo montar.py quando o plano tem "som". Grava:
  <projeto>/saida/voz.wav   (só a voz, no tamanho final; a nota mede silêncio nela)
  <projeto>/saida/mix.wav   (voz + trilha + efeitos; o render normaliza para -14 LUFS)
  <projeto>/saida/som.json  (trilha e medidas, cada evento com som, nível, desvio do pico e o que caiu e por quê)

Trilha só quando o plano pede: sem "trilha" (ou com "trilha": null, false ou "nenhuma") o áudio sai só com a voz e os efeitos.
Plano: "som": {"trilha": "holizna-opinions", "inicio": 24, "abaixo_db": 22, "efeitos": true,
               "sons": {"pop": "woven-pop-hand", ...}}   ("inicio" e "sons" são opcionais)
Bancos: o Banco-Premium (linha banco_premium do config, opcional) é consultado primeiro. Um cue com "som" toca aquele arquivo.

Rodízio: cada tipo de cue tem uma fila de 5 a 10 sons escolhidos pelas medidas (scripts/rodizio_sons.py grava
base/rodizio-sons.json; fila "premium" com o Banco-Premium, "estudio" sem ele). A ordem da fila sai da semente
("som": {"semente": 7}; sem ela, o nome da pasta do projeto): mesma semente = mesmo vídeo. Nenhum som toca duas vezes no
mesmo vídeo: o tipo pega o primeiro da fila que ainda não tocou, depois a fila vizinha (VIZINHOS); um som pedido pelo nome
que já tocou é trocado por outro do mesmo grupo. Itens da mesma sequência ("seq") são uma peça só e dividem o som.
Tipos casados com efeito, além dos de sempre: hud, notificacao, camera, zoom, fogo, papel, glitch, dinheiro.
"""
import zlib
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from comum import SKILL, arquivo_do_corte, catalogo, grava_json, le_json  # noqa: E402
import regra_som as R  # noqa: E402  (pop não acompanha toda peça)

SR = 48000


def le(caminho, inicio=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(inicio), "-i", str(caminho)]
    if dur:
        cmd += ["-t", str(dur)]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        sys.exit(f"✖ não li {caminho}")
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()


def nivel_db(x, janela=None):
    """RMS em dB; com janela, o da janela mais forte (em segundos)."""
    m = x.mean(axis=1)
    if janela:
        n = int(SR * janela)
        if len(m) > n:
            k = len(m) // n
            m = m[: k * n].reshape(k, n)
            return float(20 * np.log10(np.sqrt((m ** 2).mean(axis=1)).max() + 1e-9))
    return float(20 * np.log10(np.sqrt((m ** 2).mean()) + 1e-9))


def _kit():
    import importlib.util
    spec = importlib.util.spec_from_file_location("sound_kit", SKILL / "motor" / "sound.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# som do banco para cada tipo de movimento (nome do arquivo no banco, sem extensão); o plano troca em "som": {"sons": {...}}
# (reserva: só vale sem o base/rodizio-sons.json; lista = alterna em ordem, o mesmo vídeo sempre sai igual)
SONS_PADRAO = {"pop": "woven-pop-hand", "tick": "woven-tick-sound", "click": "clique-interruptor", "type": "teclado-digitando",
               "whoosh": ["woven-fast-whoosh", "fs-683101-quick-woosh", "fs-389590-swing-woosh", "fs-427823-whoosh-1"], "impacto": "woven-bass-impact", "notes": "sucesso-metal", "pulse": "kenney-blip-1",
               "troca": "woven-swish-whoosh-large", "transicao": "woven-deep-whoosh", "sucesso": "sucesso-metal",
               "brilho": "kenney-brilho-1", "contagem": "contagem-bip"}
# com o Banco-Premium no cofre, estes tipos usam o som premium (escolhidos pelas medidas: curtos e com o ponto forte
# cedo); os outros tipos e o que o plano pedir em "som": {"sons": {...}} continuam valendo
SONS_PREMIUM = {"whoosh": ["whoosh-swipe-13", "whoosh-fino", "cinematicwhooshes-pro-10", "whoosh-swipe-07"],
                "troca": ["whoosh-swipe-06", "whoosh-fino-02"], "impacto": ["cinematichits-pro-07", "impact-bass", "cinematic-impacto-05"],
                "transicao": ["transicao-profunda-07", "transicao-profunda-09"], "subida": ["riser-reverso", "riser-curto-distorcido"], "click": ["futurista-click-05", "ui-interface-02"]}
# nomes antigos (acervo da skill) → nome no banco
ANTIGOS = {"lofi-opinions": "holizna-opinions", "lofi-families": "holizna-families", "hiphop-coins": "holizna-coins",
           "tensao-tension-in-the-air": "holizna-tension-in-the-air", "alegre-happy-dance": "holizna-happy-dance",
           "corporativa-earth": "holizna-earth", "corporativa-bouncing": "holizna-bouncing",
           "swish-1": "oga-swish-1", "swish-2": "oga-swish-2", "success-1": "kenney-success-1", "brilho-1": "kenney-brilho-1"}

# som do Banco-Premium pedido pelo nome (direcao_auto, direções de vitrine) quando o Premium NÃO está (produto vendido,
# modo básico/intermediário, ESTUDIO_SEM_PREMIUM=1): o equivalente CC0 do Banco-Estudio, escolhido pelo papel do som
# (curadoria pelo uso real do criativo do escritório). Nome que não está aqui cai no tipo do cue.
EQUIVALENTE_ESTUDIO = {
    "cinematic-impacto-05": "woven-bass-impact", "cinematichits-pro-07": "woven-bass-impact", "impact-bass": "kenney-impacto-1",
    "whoosh-fino": "woven-fast-whoosh", "whoosh-fino-02": "fs-683101-quick-woosh", "whoosh-fino-03": "woven-fast-whoosh",
    "whoosh-fino-05": "fs-683101-quick-woosh", "whoosh-swipe-06": "woven-swish-whoosh-large", "whoosh-swipe-07": "woven-fast-whoosh",
    "whoosh-swipe-13": "woven-fast-whoosh", "cinematicwhooshes-pro-10": "woven-swish-whoosh-large",
    "cinematicwhooshes-pro-14": "woven-deep-whoosh", "transicao-profunda-07": "woven-deep-whoosh", "transicao-profunda-09": "woven-deep-whoosh",
    "hud-acerto-pop-up": "woven-pop-hand", "hud-confirmacao-rapida": "kenney-pop-2", "hud-feedback-instantaneo": "pop-interface",
    "hud-pop-up-02": "kenney-pop-1", "hud-pop-up-03": "kenney-pop-3", "hud-pop-up-04": "woven-pop-hand", "hud-pop-up-05": "kenney-pop-4",
    "hud-pop-up-06": "fs-467951-ui-button-click", "hud-erro-pop-up": "kenney-erro-1",
    "futurista-click-03": "kenney-click-1", "futurista-click-05": "kenney-click-3", "ui-interface-02": "fs-268108-button-tick",
    "riser-curto-distorcido": "fs-685256-riser-sound-effect-short", "riser-reverso": "fs-561207-riser",
    "02-glitch": "fs-332711-glitch", "papel-amassado": "fs-667399-scribble",
}


# fila esgotada (mais peças do tipo que sons na fila): tenta a vizinha antes de repetir
VIZINHOS = {"pop": ["hud", "click", "tick"], "tick": ["click", "pop"], "click": ["tick", "hud"], "hud": ["pop", "notificacao", "click"],
            "notificacao": ["hud", "pop"], "whoosh": ["troca", "transicao"], "troca": ["whoosh", "transicao"], "transicao": ["whoosh", "troca"],
            "impacto": ["glitch", "fogo"], "glitch": ["impacto", "click"], "fogo": ["impacto", "whoosh"], "papel": ["whoosh", "troca"],
            "camera": ["zoom", "click"], "zoom": ["camera", "whoosh"], "subida": ["transicao"], "sucesso": ["notes", "brilho"],
            "notes": ["sucesso", "brilho"], "brilho": ["sucesso", "notes"], "contagem": ["tick", "pulse"], "pulse": ["contagem", "tick"],
            "type": ["click", "tick"], "dinheiro": ["sucesso", "impacto"]}


def le_rodizio():
    arq = SKILL / "base" / "rodizio-sons.json"
    return le_json(arq) if arq.exists() else None


class Escolha:
    """Qual som toca em cada cue: rodízio por semente, sem repetir no vídeo."""

    def __init__(self, idx, premium, plano_sons, semente):
        self.idx, self.plano, self.semente = idx, plano_sons, semente
        self.rod = le_rodizio()
        self.banco = "premium" if premium else "estudio"
        self.filas, self.tocou, self.por_seq, self.vez = {}, {}, {}, {}
        self.grupo = {Path(i["arquivo"]).stem: i.get("grupo") for i in idx.values()}

    def fila(self, ty):
        if ty not in self.filas:
            f = []
            if self.rod:
                toda = self.rod.get(self.banco, {}).get(ty, [])
                f = [x["som"] for x in toda if x["som"] in self.idx]
                # Premium só em parte (banco essencial): a fila do Banco-Estudio completa. Som tirado pela regra da casa
                # (ui-interface-*, regra_som.filtra_banco) não conta como falta: com o Premium inteiro a fila não muda.
                if self.banco == "premium" and any(x["som"] not in self.idx and not R.FORA_DO_PADRAO.match(x["som"]) for x in toda):
                    f += [x["som"] for x in self.rod.get("estudio", {}).get(ty, []) if x["som"] in self.idx and x["som"] not in f]
            if not f:                                            # sem rodízio gravado: a tabela antiga
                v = (SONS_PREMIUM.get(ty) if self.banco == "premium" else None) or SONS_PADRAO.get(ty) or []
                f = [n for n in ([v] if isinstance(v, str) else v) if ANTIGOS.get(n, n) in self.idx]
            rng = np.random.default_rng([self.semente, zlib.crc32(ty.encode())])
            self.filas[ty] = [f[k] for k in rng.permutation(len(f))]
        return self.filas[ty]

    def livre(self, nomes):
        return next((n for n in nomes if n not in self.tocou), None)

    def tipo_do_nome(self, nome):
        g = self.grupo.get(ANTIGOS.get(nome, nome))
        return (self.rod or {}).get("grupo_tipo", {}).get(g)

    def escolhe(self, c):
        """(nome no banco ou None para sintetizar, como foi escolhido)."""
        ty, seq = c["type"], c.get("seq")
        if seq and seq in self.por_seq:
            return self.por_seq[seq], "mesma sequência"
        nome, como = None, ""
        pedido = c.get("som")
        if pedido:
            if ANTIGOS.get(pedido, pedido) not in self.idx and EQUIVALENTE_ESTUDIO.get(pedido) in self.idx:
                pedido = EQUIVALENTE_ESTUDIO[pedido]             # sem o Banco-Premium: o equivalente do Banco-Estudio
            if ANTIGOS.get(pedido, pedido) in self.idx:
                if pedido not in self.tocou:
                    nome, como = pedido, "pedido pela cena"
                else:                                            # já tocou: outro do mesmo grupo
                    t2 = self.tipo_do_nome(pedido) or (ty if ty != "fx" else None)
                    nome = self.livre(self.fila(t2)) if t2 else None
                    nome, como = (nome, f"pedido {pedido} já tocou: rodízio de {t2}") if nome else (pedido, "pedido pela cena (repetido)")
        if not nome and ty in self.plano:                        # o plano fixou o som do tipo
            v = self.plano[ty]
            lista = [v] if isinstance(v, str) else list(v)
            k = self.vez.get(ty, 0)
            nome = self.livre(lista[k:] + lista[:k])
            self.vez[ty] = k + 1
            como = "plano" if nome else ""
        if not nome and ty != "fx":
            for t2 in [ty, *VIZINHOS.get(ty, [])]:
                nome = self.livre(self.fila(t2))
                if nome:
                    como = f"rodízio de {t2}"
                    break
            if not nome and self.fila(ty):                       # tudo já tocou: o que menos tocou
                nome = min(self.fila(ty), key=lambda n: self.tocou.get(n, 0))
                como = f"rodízio de {ty} (repetido: fila esgotada)"
        if nome:
            self.tocou[nome] = self.tocou.get(nome, 0) + 1
            if seq:
                self.por_seq[seq] = nome
        return nome, como


def indice_do_banco():
    """{nome do arquivo sem extensão: item do catálogo} para sons e trilhas."""
    idx = {}
    for nome in ("sons", "trilhas"):
        for i in catalogo(nome):                  # o premium vem primeiro: no nome repetido, fica o premium
            idx.setdefault(Path(i["arquivo"]).stem, i)
    return idx


def do_banco(idx, nome):
    nome = ANTIGOS.get(nome, nome)
    if nome not in idx:
        sys.exit(f"✖ \"{nome}\" não está no banco de mídia (veja catalogo/sons.json e trilhas.json)")
    return idx[nome]


def sintetiza(kit, c, rng):
    """Um cue vira um som mono ou estéreo curto (array N x 2), com os instrumentos do sound.py."""
    ty, s = c["type"], float(c.get("s", 1.0))
    H = lambda n: kit.hz(n)
    if ty == "pop":
        f0 = 520 * (1 + 0.15 * rng.standard_normal())
        x = kit.pop(0.25 * s, f0, f0 / 2, 0.08)
    elif ty == "tick":
        x = kit.marimba(H(c.get("note", "A4")), 0.14 * s, 0.22)
    elif ty == "click":
        x = kit.noise_burst(rng, 0.05, 900, 3000, 0.008) * 0.25 * s
        y = kit.pop(0.12 * s, 240, 150, 0.03)
        n = max(len(x), len(y)); x = np.pad(x, (0, n - len(x))) + np.pad(y, (0, n - len(y)))
    elif ty == "impacto":
        x = kit.boom(0.5 * s, 90, 45, 0.35)
    elif ty == "pulse":
        n, ev = int(c.get("n", 3)), float(c.get("every", 0.4))
        x = np.zeros(int((n * ev + 0.6) * kit.SR))
        for i in range(n):
            y = kit.pulse(0.5 * s); a = int(i * ev * kit.SR); x[a:a + len(y)] += y[:len(x) - a]
    elif ty in ("type", "notes", "whoosh"):
        d = float(c.get("len", 0.4 if ty != "type" else 1.0))
        m = kit.Mix(d + 1.2, rng)
        if ty == "whoosh":
            kit.whoosh_noise(m, d, d, 0.35 * s)
        elif ty == "type":
            rate = float(c.get("rate", 16)); tap = ["D3", "F3", "A3", "G3", "C4", "A3", "F3", "D3", "G3", "A3"]
            for i in range(int(d * rate)):
                tt = i / rate + (rng.random() - 0.5) * 0.25 / rate
                m.add("keys", max(0, tt), kit.felt(H(tap[(i * 7) % 10]), (0.06 + 0.03 * rng.random()) * s, dec=0.08), pan=((i * 37) % 11 - 5) / 12)
        else:
            for i, nota in enumerate(c.get("notes", ["D4", "F4", "A4"])):
                m.add("keys", i * float(c.get("step", 0.07)), kit.marimba(H(nota), 0.16 * s, 0.4), pan=(-0.3 if i % 2 else 0.3))
        st = sum(m.bus.values())
        if ty == "whoosh":                        # o whoosh do kit termina em t: começa d antes
            return st, -d
        return st, 0.0
    else:
        return None, 0.0
    pan = float(c.get("pan", 0))
    st = np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1)
    return st, 0.0


CLASSES = {"destaque": -12.0, "medio": -15.0, "pequeno": -18.0, "baixo": -20.0}
ORDEM = {"destaque": 3, "medio": 2, "pequeno": 1, "baixo": 0}
ESPACO, DESTAQUE_A_CADA, CAUDA = 0.65, 6.0, 0.8
ALVO_TRILHA, DUCK_MAX, ATAQUE, SOLTURA = 22.0, 8.0, 0.015, 0.35


def ponto_forte(fx):
    """Primeiro bloco de 5 ms a menos de 1 dB do bloco mais forte (em amostras)."""
    b = int(0.005 * SR)
    nb = max(1, len(fx) // b)
    rms = np.sqrt((fx[: nb * b].reshape(nb, b, -1) ** 2).mean(axis=(1, 2)) + 1e-20)
    rdb = 20 * np.log10(rms)
    return int(np.where(rdb >= rdb.max() - 1.0)[0][0]) * b + b // 2


def densidade(cues, dur, tem_pecas):
    """Escolhe quais cues tocam: 0,65 s entre sons, sequências inteiras, destaque no máximo 1 a cada 6 s."""
    for c in cues:
        c["nivel"] = c.get("nivel", "medio")
    ordem = sorted(cues, key=lambda c: (-int(bool(c.get("forcar"))), -ORDEM[c["nivel"]], c["t"]))
    ficam, caem = [], []
    for c in ordem:
        perto = [f for f in ficam if abs(f["t"] - c["t"]) < ESPACO and not (c.get("seq") and f.get("seq") == c.get("seq"))]
        if perto and not c.get("seq"):
            caem.append({**c, "caiu": f"a menos de {ESPACO} s de {perto[0]['type']} em {perto[0]['t']:.2f} s"})
        else:
            ficam.append(c)
    ficam.sort(key=lambda c: c["t"])
    ultimo = -1e9
    for c in ficam:
        if c["nivel"] == "destaque":
            if c["t"] - ultimo < DESTAQUE_A_CADA:
                c["nivel"], c["rebaixado"] = "medio", True
            else:
                ultimo = c["t"]
    if not tem_pecas:
        teto = int(max(5, dur / 15))
        if len(ficam) > teto:
            caem += [{**c, "caiu": f"sem peças: teto de {teto} sons"} for c in ficam[teto:]]
            ficam = ficam[:teto]
    return ficam, caem


def duck(voz, n):
    """Ganho da trilha (linear, por amostra): até -8 dB onde a voz fala, ataque 15 ms e soltura 350 ms."""
    q = int(0.01 * SR)
    k = n // q
    m = voz[: k * q].mean(axis=1).reshape(k, q)
    db = 20 * np.log10(np.sqrt((m ** 2).mean(axis=1)) + 1e-9)
    fala = db > np.percentile(db, 90) - 20
    alvo = np.where(fala, -DUCK_MAX, 0.0)
    g = np.zeros(k)
    a_at, a_so = np.exp(-0.01 / ATAQUE), np.exp(-0.01 / SOLTURA)
    for i in range(k):
        prev = g[i - 1] if i else 0.0
        a = a_at if alvo[i] < prev else a_so
        g[i] = a * prev + (1 - a) * alvo[i]
    g = np.interp(np.arange(n) / q, np.arange(k), g)
    return 10 ** (g / 20)


def trilha_no_tamanho(caminho, inicio, n):
    """Lê a trilha desde "inicio"; se acabar antes do vídeo, repete com crossfade de 1 s."""
    x = le(caminho, inicio)
    if len(x) >= n:
        return x[:n]
    inteira = le(caminho, 0)
    cf = int(1.0 * SR)
    while len(x) < n:
        rampa = np.linspace(0, 1, cf)[:, None]
        x[-cf:] = x[-cf:] * (1 - rampa) + inteira[:cf] * rampa
        x = np.vstack([x, inteira[cf:]])
    return x[:n]


SEM_TRILHA = (None, False, "", "nenhuma", "sem", "sem trilha")


def mixar(proj, dados, s):
    from loudness import integrado, pico_real
    proj = Path(proj)
    s = {"trilha": None, "abaixo_db": ALVO_TRILHA, "efeitos": True, **s}
    sem_trilha = s["trilha"] in SEM_TRILHA          # sem "trilha" no plano, ou null/false/"nenhuma": o áudio é a voz (e os efeitos)
    idx = R.filtra_banco(indice_do_banco(), s)              # ui-interface-* fora do padrão
    premium = any(i.get("banco") == "premium" for i in idx.values())
    sons = {k: v for k, v in s.get("sons", {}).items() if isinstance(v, (str, list))} if isinstance(s.get("sons"), dict) else {}
    if "troca_de_tela" in s:                       # campos antigos do plano
        sons["troca"] = s["troca_de_tela"]
    if "transicao_longa" in s:
        sons["transicao"] = s["transicao_longa"]
    semente = int(s.get("semente", zlib.crc32(proj.name.encode()) % 2 ** 31))
    esc = Escolha(idx, premium, sons, semente)
    dur = dados["dur"]
    n = int(round(dur * SR))
    voz = le(arquivo_do_corte(proj))[:n]
    voz = np.vstack([voz, np.zeros((n - len(voz), 2), np.float32)]).astype(np.float64)
    v_lufs = integrado(voz)
    voz *= 10 ** ((-14.0 - v_lufs) / 20)          # voz em -14 LUFS: os níveis dos efeitos são picos nessa régua
    v_lufs = -14.0

    # trilha: começa no "enche aos" (ou no inicio do plano), abaixada pela voz, 22 dB abaixo dela medida com o abaixamento
    if sem_trilha:
        trilha, inicio, medidas, trilha_lufs = None, 0.0, [], None
        mix = voz.copy()
    else:
        trilha = do_banco(idx, s["trilha"])
        inicio = s.get("inicio", trilha.get("enche_aos_s") or 0.0)
        mus = trilha_no_tamanho(trilha["caminho"], inicio, n).astype(np.float64)
        env = duck(voz, n)
        ent, sai = int(1.0 * SR), int(1.2 * SR)
        env[:ent] *= np.linspace(0, 1, ent)
        env[-sai:] *= np.linspace(1, 0, sai)
        alvo = v_lufs - s["abaixo_db"]
        g, medidas = 1.0, []
        for _ in range(3):
            m = integrado(mus * env[:, None] * g)
            medidas.append(round(m, 2))
            if abs(m - alvo) <= 0.3:
                break
            g *= 10 ** ((alvo - m) / 20)
        trilha_lufs = integrado(mus * env[:, None] * g)
        mix = voz + mus * env[:, None] * g

    log, caidos, desvios = [], [], []
    cues_arq = proj / "saida" / "cues.json"
    if s["efeitos"] and cues_arq.exists():
        kit, rng = _kit(), np.random.default_rng(7)
        cues = le_json(cues_arq)["cues"]
        for c in cues:                              # o motor guarda as opções do cue em "o" ou no próprio cue
            c.update(c.get("o", {}) if isinstance(c.get("o"), dict) else {})
        tem_pecas = any(c.get("peca") is not None for c in cues)
        ficam, caidos = R.aplica(cues, dur, tem_pecas, s, densidade)   # regra da casa + densidade + teto
        tocadas = {}
        for c in ficam:
            ty = c["type"]
            nome, como = esc.escolhe(c)                          # rodízio sem repetir; a cena pode pedir um som pelo nome
            if R.estourou(nome, tocadas, s):                     # o mesmo arquivo no máximo 2 vezes
                caidos.append({**c, "caiu": f"{nome} já tocou {R.MAX_VEZES} vezes"})
                continue
            if nome and ANTIGOS.get(nome, nome) in idx:
                item = do_banco(idx, nome)
                fx = le(item["caminho"]).astype(np.float64)
                origem = item["arquivo"]
            else:
                fx, _ = sintetiza(kit, c, rng)
                if fx is None:
                    continue
                fx, origem, como = fx.astype(np.float64), "sintetizado (sound.py)", "sem som no banco"
            pf = ponto_forte(fx)
            corte = min(len(fx), pf + int(CAUDA * SR))          # cauda cortada 0,8 s depois do pico, com fade
            fx = fx[:corte].copy()
            fo = min(int(0.05 * SR), len(fx) // 3)
            if fo:
                fx[-fo:] *= np.linspace(1, 0, fo)[:, None]
            nivel = CLASSES[c["nivel"]]
            fx *= 10 ** ((nivel - pico_real(fx)) / 20)
            a = int(round(c["t"] * SR)) - pf                     # o pico cai no instante do evento
            if a < 0:
                fx, a = fx[-a:], 0
            if a >= n:
                continue
            b = min(n, a + len(fx))
            mix[a:b] += fx[: b - a]
            real = a + ponto_forte(fx) if b - a == len(fx) else a + pf
            desvio = (real / SR - c["t"]) * 1000
            desvios.append(abs(desvio))
            log.append({"t": round(c["t"], 3), "tipo": ty, "som": origem, "escolha": como, "nivel": c["nivel"], "pico_dbfs": nivel,
                        "desvio_ms": round(desvio, 2), "seq": c.get("seq"), "rebaixado": c.get("rebaixado", False)})

    pico = float(np.abs(mix).max())
    vezes = {}
    for e in log:
        if e["som"] != "sintetizado (sound.py)":
            vezes.setdefault(e["som"], set()).add(e["seq"] or f"t{e['t']}")
    repetidos = {k: len(v) for k, v in vezes.items() if len(v) > 1}   # mesma sequência = uma peça
    if pico > 0.98:
        mix *= 0.98 / pico
    saida = proj / "saida"
    saida.mkdir(exist_ok=True)
    for nome, x in (("voz.wav", voz), ("mix.wav", mix)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le",
                        str(saida / nome)], input=x.astype(np.float32).tobytes(), check=True)
    grava_json(saida / "som.json", {"trilha": trilha["arquivo"] if trilha else None, "inicio_s": round(inicio, 2), "voz_lufs": v_lufs,
                                    "trilha_lufs_com_duck": round(trilha_lufs, 2) if trilha else None,
                                    "abaixo_da_voz_db": round(v_lufs - trilha_lufs, 2) if trilha else None,
                                    "passadas": medidas, "duck_max_db": DUCK_MAX,
                                    "maior_desvio_ms": round(max(desvios, default=0), 2), "semente": semente,
                                    "rodizio": "base/rodizio-sons.json" if esc.rod else "tabela antiga (SONS_PADRAO)",
                                    "fila": esc.banco, "sons_distintos": len(vezes), "repetidos": repetidos,
                                    "pico_mix_dbfs": round(20 * np.log10(pico + 1e-9), 2), "eventos": log,
                                    "caidos": [{"t": c["t"], "tipo": c["type"], "motivo": c["caiu"]} for c in caidos]})
    sobre_trilha = (f"trilha {Path(trilha['arquivo']).stem} desde {inicio:.1f} s, {v_lufs - trilha_lufs:.1f} dB abaixo da voz (com o abaixamento)"
                    if trilha else "sem trilha (o plano não pediu)")
    print(f"✓ som: {sobre_trilha} · {len(log)} som(ns), {len(caidos)} caído(s) pela densidade · maior desvio do pico "
          f"{max(desvios, default=0):.1f} ms · {len(vezes)} sons distintos, {len(repetidos)} repetido(s), semente {semente}")
    return saida / "mix.wav"
