"""Lote de criativos (Formato 1 · falado): uma pasta com N vídeos 9:16 vira N projetos e passa pela fila.

Cada vídeo `<lote>/<nome>.mp4` vira o projeto `<lote>/<nome>/`. Etapas por vídeo:
  --preparar   transcrever -> corte (cortar + conferir_corte) -> rosto -> plano (plano_padrao.py, se não houver plano.json)
  --previas    prévia leve (montar.py --rascunho, meia resolução)
  --aprovar 1,3,5 | --aprovar-todos   o dono aprova a lista das prévias (números da tabela do --status)
  --finais     final (montar.py --aprovar + render) -> nota.py (portão) -> exportar.py
  --status     tabela do lote (etapa, status, tempo, pid); --relatorio regrava relatorio-lote.md e folha-lote.jpg
  --simular    imprime o plano de execução (a fila) sem rodar nada nem gravar nada (--fase preparar|previas|finais)

Uso (lote = a própria pasta de entrada):
  PY=~/.estudio-video/venv/bin/python
  $PY scripts/lote_criativos.py --entrada ~/lote-x --preparar [--formato reels-15|reels-30|criativo-longo] [--paralelo 3]
  $PY scripts/lote_criativos.py --entrada ~/lote-x --previas
  $PY scripts/lote_criativos.py --entrada ~/lote-x --status
  $PY scripts/lote_criativos.py --entrada ~/lote-x --aprovar 1,3,5      (ou --aprovar-todos)
  $PY scripts/lote_criativos.py --entrada ~/lote-x --finais [--entrega ~/lote-x/entrega]

Render que não morre: o comando volta na hora. Uma fila desacoplada da sessão (start_new_session) lança até
`--paralelo` vídeos de cada vez (padrão 3, teto 4); cada vídeo roda num processo próprio, também desacoplado, e escreve
`<projeto>/render.log`. Estado em `<lote>/lote-estado.json` (lock + escrita atômica). RETOMADA: rode o mesmo comando de
novo; as etapas concluídas (saída existente) são puladas e só as que pararam ou morreram (pid morto) são relançadas.
Render padrão = ffmpeg NATIVO (render_nativo.py: zoom, legenda, peças, LUT e som numa passada, ~10 s por criativo de 30 s);
hyperframes só se o plano pedir peça de vitrine (--motor hyperframes força). O motor usado vai para o relatório.
Os núcleos (hyperframes) são divididos: cada render usa `--workers` = max(2, núcleos // paralelo) (ESTUDIO_WORKERS no montar.py).
Recorte da pessoa: só roda se o plano tiver cena `fundo` (o montar.py faz; o tempo entra no relatório); nunca por padrão.
Um vídeo que falha não para os outros. Relatório com tempos, notas do portão e o que ficou para trás: relatorio-lote.md.
Contrato com o plano padrão: `plano_padrao.py <projeto> --formato reels-15|reels-30` (grava <projeto>/plano.json).

BLOCOS (modelo Oxigênio): em vez de um .mp4 por criativo, os blocos gravados separados ficam em <lote>/blocos/ e
<lote>/combinacoes.csv diz quais juntar (cabeçalho `nome,gancho,meio,cta`; `corpo` vale como `meio`; vírgula ou ponto
e vírgula; o valor é o nome do arquivo em blocos/, com ou sem extensão; meio em várias partes com `+`; cta pode ficar
vazio). Cada linha vira o projeto <lote>/<nome>/ e a etapa transcrever vira juntar_blocos.py (cada bloco é transcrito
uma vez só, cache em <lote>/.blocos-cache, e sai o trechos.json com papel gancho/meio/cta que o cortar.py junta e o
plano padrão usa). Duração livre: o formato do plano sai da duração do corte. Vídeo solto na pasta segue como antes.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    import fcntl
except ImportError:                            # Windows: trava pelo msvcrt
    fcntl = None
    import msvcrt

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from modo import PERFIS, perfil  # noqa: E402
SKILL = AQUI.parent
EXT = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}
FASES = {"preparar": ["transcrever", "corte", "rosto", "plano"],
         "previas": ["previa"],
         "finais": ["final", "nota", "export"]}
ETAPAS = [e for f in FASES.values() for e in f]
COLUNAS = ["transcrever", "corte", "rosto", "plano", "previa", "recorte", "final", "nota", "export"]
FORMATOS = ("reels-15", "reels-30", "criativo-longo")
COMBINACOES = "combinacoes.csv"
PASTA_BLOCOS = "blocos"
TETO_PARALELO = 4
META_S = 300                                   # meta: criativo do bruto ao export em até 5 min (medida num de ~60 s)
EXIGE = {"previas": "preparar", "finais": "previas"}      # fase que precisa estar pronta antes


# ---------------------------------------------------------------- estado (lock + escrita atômica)
class Estado:
    def __init__(self, lote):
        self.lote = Path(lote)
        self.arq = self.lote / "lote-estado.json"
        self.trava = self.lote / ".lote-estado.lock"

    def le(self):
        try:
            return json.loads(self.arq.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"videos": {}}

    def muda(self, fn):
        """Lê, aplica fn(estado) e grava atomicamente sob lock exclusivo (vários processos escrevem ao mesmo tempo)."""
        self.lote.mkdir(parents=True, exist_ok=True)
        with open(self.trava, "w") as lk:
            if fcntl:
                fcntl.flock(lk, fcntl.LOCK_EX)
            else:
                msvcrt.locking(lk.fileno(), msvcrt.LK_LOCK, 1)
            est = self.le()
            est.setdefault("videos", {})
            fn(est)
            tmp = self.arq.with_name(f".lote-estado.{os.getpid()}.tmp")
            tmp.write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, self.arq)
            return est


def vivo(pid):
    if not pid:
        return False
    if sys.platform == "win32":                # no Windows os.kill(pid, 0) MATA o processo: pergunta ao tasklist
        r = subprocess.run(["tasklist", "/FI", f"PID eq {int(pid)}", "/NH"], capture_output=True, text=True, errors="replace")  # o tasklist escreve na página do console (cp850)
        return str(int(pid)) in r.stdout
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except (OSError, ValueError, OverflowError):
        return False
    return True


def marca_mortos(est, vivo_fn=vivo):
    """Etapa 'rodando' com pid morto vira 'morreu' (será relançada). Devolve quantas mudaram."""
    n = 0
    for v in est.get("videos", {}).values():
        for e in v.get("etapas", {}).values():
            if e.get("status") == "rodando" and not vivo_fn(e.get("pid")):
                e["status"] = "morreu"
                e["fim"] = e.get("fim") or time.time()
                n += 1
    return n


def acha_videos(lote):
    return sorted(p for p in Path(lote).iterdir() if p.is_file() and p.suffix.lower() in EXT and not p.name.startswith("."))


def resolve_bloco(lote, valor):
    """Arquivo do bloco em <lote>/blocos/: nome exato, ou sem extensão (uma só correspondência)."""
    pasta = Path(lote) / PASTA_BLOCOS
    valor = valor.strip()
    if (pasta / valor).is_file():
        return pasta / valor
    achados = [p for p in pasta.iterdir() if p.is_file() and p.stem == valor and p.suffix.lower() in EXT] if pasta.is_dir() else []
    if len(achados) == 1:
        return achados[0]
    if not achados:
        raise SystemExit(f"✖ {COMBINACOES}: bloco \"{valor}\" não está em {pasta}")
    raise SystemExit(f"✖ {COMBINACOES}: \"{valor}\" bate com {len(achados)} arquivos ({', '.join(p.name for p in achados)}); escreva com a extensão")


def le_combinacoes(lote):
    """{nome: [[papel, caminho], ...]} do <lote>/combinacoes.csv, na ordem gancho, meio (1+ partes), cta. Vazio se não houver."""
    arq = Path(lote) / COMBINACOES
    if not arq.exists():
        return {}
    linhas = [ln for ln in arq.read_text(encoding="utf-8-sig").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    if not linhas:
        return {}
    sep = ";" if linhas[0].count(";") > linhas[0].count(",") else ","
    leitor = csv.reader(linhas, delimiter=sep)
    cab = [{"corpo": "meio"}.get(c.strip().lower(), c.strip().lower()) for c in next(leitor)]
    if not {"nome", "gancho", "meio"} <= set(cab):
        raise SystemExit(f"✖ {COMBINACOES}: o cabeçalho precisa de nome, gancho e meio (e cta, opcional). Achei: {', '.join(cab)}")
    out = {}
    for n, cel in enumerate(leitor, 2):
        row = {c: (cel[k].strip() if k < len(cel) else "") for k, c in enumerate(cab)}
        nome = row["nome"]
        if not nome:
            raise SystemExit(f"✖ {COMBINACOES} linha {n}: sem nome")
        if nome in out:
            raise SystemExit(f"✖ {COMBINACOES}: nome \"{nome}\" repetido")
        if any(c in nome for c in "/\\:") or nome.startswith("."):
            raise SystemExit(f"✖ {COMBINACOES} linha {n}: nome inválido \"{nome}\"")
        if not row["gancho"] or not row["meio"]:
            raise SystemExit(f"✖ {COMBINACOES} linha {n} ({nome}): falta o {'gancho' if not row['gancho'] else 'meio'}")
        blocos = [["gancho", str(resolve_bloco(lote, row["gancho"]).resolve())]]
        blocos += [["meio", str(resolve_bloco(lote, m).resolve())] for m in row["meio"].split("+") if m.strip()]
        if row.get("cta"):
            blocos.append(["cta", str(resolve_bloco(lote, row["cta"]).resolve())])
        out[nome] = blocos
    return out


def nomes(lote, est=None):
    """Ordem estável dos vídeos (a numeração do --status / --aprovar)."""
    est = est or {}
    achados = [p.stem for p in acha_videos(lote)] if Path(lote).exists() else []
    try:
        achados += list(le_combinacoes(lote)) if Path(lote).exists() else []
    except SystemExit:                         # CSV com erro: o --status mostra o que já está no estado
        pass
    return sorted(set(achados) | set(est.get("videos", {})))


# ---------------------------------------------------------------- checagem de saída (retomada)
def le(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def saida_existe(proj, etapa, ev):
    """A saída da etapa está lá? (transcrever/corte/rosto/plano aceitam trabalho feito antes do lote)."""
    if etapa == "transcrever":
        if (proj / "blocos.pedido.json").exists():     # criativo de blocos: a junção (juntar_blocos.py) também terminou
            return all((proj / f).exists() for f in ("transcricao.json", "trechos.json", "blocos.json"))
        return (proj / "transcricao.json").exists()
    if etapa == "corte":
        return (proj / "corte.json").exists() and (proj / "conferencia_corte.json").exists() and bool(le(proj / "conferencia_corte.json").get("passou", True))
    if etapa == "rosto":
        return (proj / "rosto.json").exists()
    if etapa == "plano":
        return (proj / "plano.json").exists()
    if ev.get("status") != "ok":                       # o resto só vale se este lote fez
        return False
    if etapa == "previa":
        return (proj / "saida" / "rascunho.mp4").exists()
    if etapa == "final":
        return (proj / "saida" / "video.mp4").exists()
    if etapa == "nota":
        return bool(le(proj / "nota.json").get("passou"))
    if etapa == "export":
        return bool(ev.get("destino")) and Path(ev["destino"]).exists()
    return False


def etapa_ok(lote, nome, v, etapa):
    ev = v.get("etapas", {}).get(etapa, {})
    return saida_existe(Path(lote) / nome, etapa, ev)


def fase_pronta(lote, nome, v, fase):
    return all(etapa_ok(lote, nome, v, e) for e in FASES[fase])


def pendentes_da_fase(lote, est, fase, so_aprovados=False):
    """Vídeos que precisam de trabalho nesta fase e já podem começar (fase anterior pronta)."""
    out = []
    for nome, v in est.get("videos", {}).items():
        if fase_pronta(lote, nome, v, fase):
            continue
        if fase in EXIGE and not fase_pronta(lote, nome, v, EXIGE[fase]):
            continue
        if fase == "finais" and not v.get("aprovado"):
            continue
        out.append(nome)
    return sorted(out)


def worker_vivo(v, vivo_fn=vivo):
    return any(e.get("status") == "rodando" and vivo_fn(e.get("pid")) for e in v.get("etapas", {}).values())


# ---------------------------------------------------------------- execução de uma etapa (dentro do worker)
def py(script, *args):
    return [sys.executable, str(AQUI / script), *map(str, args)]


def formato_do_video(proj, forcado):
    if forcado:
        return forcado
    dur = le(proj / "corte.json").get("dur_corte") or 0
    return "reels-15" if 0 < dur <= 17 else "reels-30" if dur <= 40 else "criativo-longo"


def selo_cmd(proj, opc):
    """Selo de canto da marca (selo.py) sobre o vídeo cheio, antes do rascunho e do portão. Sem --selo, nada."""
    return [py("selo.py", proj, "--selo", opc["selo"])] if opc.get("selo") else []


def comandos(etapa, proj, v, opc):
    """Lista de comandos (cada um é lista argv) de uma etapa."""
    video = v["video"]
    if etapa == "transcrever":
        dica = opc.get("dica")
        if v.get("blocos"):                            # gancho + meio + cta: transcreve cada bloco (cache) e grava o trechos.json
            cmd = py("juntar_blocos.py", proj, "--cache", Path(opc["lote"]) / ".blocos-cache")
            return [cmd + (["--dica", dica] if dica else [])]
        cmd = py("transcrever.py", video, proj)
        if dica:
            cmd += ["--dica", dica]
        return [cmd]
    if etapa == "corte":
        return [py("cortar.py", video, proj), py("conferir_corte.py", proj)]
    if etapa == "rosto":
        return [py("rosto.py", proj)]
    if etapa == "plano":
        return [py("plano_padrao.py", proj, "--formato", formato_do_video(proj, opc.get("formato")))]
    if etapa == "previa":
        if opc.get("direcao", "auto") == "auto" and opc.get("motor", "auto") != "hyperframes":
            # direção automática (padrão de densidade): plano resolvido + direcao_auto (video.mp4 cheio) + cópia leve para a prévia
            atras = ["--com-atras"] if PERFIS[opc.get("modo") or "completo"]["recorte"] != "nao" else []   # modo básico: sem recorte
            return [py("montar.py", proj, "--so-preparar", "--motor", "nativo"), py("direcao_auto.py", proj, *atras), *selo_cmd(proj, opc),
                    ["ffmpeg", "-v", "error", "-y", "-i", str(proj / "saida" / "video.mp4"), "-vf", "scale=540:960", "-c:v", "libx264", "-preset", "veryfast",
                     "-crf", "28", "-c:a", "aac", "-b:a", "96k", str(proj / "saida" / "rascunho.mp4")]]
        return [py("montar.py", proj, "--rascunho", "--motor", opc.get("motor", "auto"))]
    if etapa == "final":
        if opc.get("direcao", "auto") == "auto" and opc.get("motor", "auto") != "hyperframes":
            return [py("montar.py", proj, "--aprovar")]            # o vídeo cheio já saiu da direção automática na prévia
        return [py("montar.py", proj, "--aprovar"), py("montar.py", proj, "--motor", opc.get("motor", "auto")), *selo_cmd(proj, opc)]
    if etapa == "nota":
        return [py("nota.py", proj)]
    if etapa == "export":
        return [py("exportar.py", proj, opc["entrega"], f"{opc.get('nome') or Path(opc['lote']).name}-{proj.name}")]
    raise ValueError(etapa)


def tem_fundo(proj):
    plano = le(proj / "plano.json")
    return any(c.get("tipo") == "fundo" for c in plano.get("cenas", []))


def roda_etapa(est, lote, nome, etapa, opc, log):
    """Roda uma etapa, grava estado/tempo. Devolve True se concluiu."""
    proj = Path(lote) / nome
    v = est.le()["videos"][nome]
    ev0 = v.get("etapas", {}).get(etapa, {})
    if saida_existe(proj, etapa, ev0):
        est.muda(lambda e: e["videos"][nome]["etapas"].setdefault(etapa, {}).update({"status": "ok", "pulou": True}))
        print(f"= {etapa}: já feita, pulo", file=log, flush=True)
        return True
    if etapa == "plano" and not (proj / "plano.json").exists() and not (AQUI / "plano_padrao.py").exists():
        msg = ("falta scripts/plano_padrao.py (o Gestão de Skills ainda não entregou). Escreva o plano.json deste vídeo "
               "à mão ou espere o plano padrão e rode --preparar de novo")
        _fecha(est, nome, etapa, "falhou", 0, msg)
        print(f"✖ {etapa}: {msg}", file=log, flush=True)
        return False
    t0 = time.time()
    est.muda(lambda e: e["videos"][nome]["etapas"].__setitem__(etapa, {"status": "rodando", "pid": os.getpid(), "inicio": t0}))
    print(f"\n=== {time.strftime('%H:%M:%S')} {etapa} ===", file=log, flush=True)
    env = dict(os.environ)
    env.setdefault("RVM_PROVIDER", "auto")
    if opc.get("modo"):
        env["ESTUDIO_MODO"] = opc["modo"]                       # modo.py: todos os scripts da etapa usam o mesmo modo
    if opc.get("workers"):
        env["ESTUDIO_WORKERS"] = str(opc["workers"])
    log.flush()
    marca = os.path.getsize(log.name)
    ok, msg = True, ""
    for cmd in comandos(etapa, proj, v, opc):
        print("$ " + " ".join(cmd), file=log, flush=True)
        r = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, env=env)
        if r.returncode != 0:
            ok, msg = False, f"{Path(cmd[1]).name} saiu com código {r.returncode}"
            break
    seg = time.time() - t0
    extra = {}
    if etapa in ("previa", "final"):
        try:
            log.flush()
            trecho = Path(log.name).read_bytes()[marca:].decode("utf-8", errors="replace")
            for ln in trecho.splitlines():
                if "recorte_s=" in ln:
                    extra["recorte_s"] = float(ln.split("recorte_s=")[1].split()[0])
                if "motor=" in ln:
                    extra["motor"] = ln.split("motor=")[1].split()[0]
        except (OSError, ValueError):
            pass
    if etapa == "export" and ok:
        extra["destino"] = _ultimo_exportado(Path(log.name))
    if ok and not saida_existe(proj, etapa, {"status": "ok", **extra}):
        ok, msg = False, "terminou mas a saída esperada não existe"
    _fecha(est, nome, etapa, "ok" if ok else "falhou", seg, msg, extra)
    print(f"{'✓' if ok else '✖'} {etapa} em {seg:.0f}s {msg}", file=log, flush=True)
    return ok


def _ultimo_exportado(log_path):
    ult = ""
    try:
        for ln in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.startswith("✓ exportado:"):
                ult = ln.split(":", 1)[1].strip()
    except OSError:
        pass
    return ult


def _fecha(est, nome, etapa, status, seg, msg="", extra=None):
    def f(e):
        d = e["videos"][nome]["etapas"].setdefault(etapa, {})
        d.update({"status": status, "fim": time.time(), "seg": round(seg, 1), "msg": msg, **(extra or {})})
    est.muda(f)


def worker(lote, nome, fase, opc):
    est = Estado(lote)
    proj = Path(lote) / nome
    proj.mkdir(parents=True, exist_ok=True)
    with open(proj / "render.log", "a", buffering=1) as log:
        print(f"\n##### {time.strftime('%Y-%m-%d %H:%M:%S')} worker pid {os.getpid()} · fase {fase} · {nome}", file=log, flush=True)
        for etapa in FASES[fase]:
            if not roda_etapa(est, lote, nome, etapa, opc, log):
                return 1
    return 0


# ---------------------------------------------------------------- fila (daemon)
def n_workers_render(paralelo, nucleos=None):
    return max(2, (nucleos or os.cpu_count() or 4) // max(1, paralelo))


def lanca_worker(lote, nome, fase, opc):
    cmd = [sys.executable, str(Path(__file__).resolve()), "--_worker", "--entrada", str(lote), "--video", nome,
           "--fase", fase, "--opc", json.dumps(opc)]
    return subprocess.Popen(cmd, start_new_session=True, stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def fila(lote, fase, paralelo, opc, espera=3.0):
    est = Estado(lote)
    filhos = {}
    falhou = set()
    (Path(lote) / "lote-fila.pid").write_text(str(os.getpid()))
    print(f"[{time.strftime('%H:%M:%S')}] fila {fase}: até {paralelo} em paralelo, {opc.get('workers')} workers por render", flush=True)
    while True:
        for nome, p in list(filhos.items()):
            if p.poll() is not None:
                if p.returncode != 0:
                    falhou.add(nome)
                del filhos[nome]
        e = est.muda(lambda x: marca_mortos(x))
        ativos = {n for n, v in e["videos"].items() if worker_vivo(v)} | set(filhos)
        fila_ = [n for n in pendentes_da_fase(lote, e, fase) if n not in ativos and n not in falhou]
        livres = paralelo - len(ativos)
        for nome in fila_[:max(0, livres)]:
            filhos[nome] = lanca_worker(lote, nome, fase, opc)
            print(f"[{time.strftime('%H:%M:%S')}] lancei {nome} (pid {filhos[nome].pid})", flush=True)
        if not ativos and not fila_[:max(0, livres)]:
            break
        time.sleep(espera)
    escreve_relatorio(lote)
    print(f"[{time.strftime('%H:%M:%S')}] fila {fase} terminou; relatório em {Path(lote) / 'relatorio-lote.md'}", flush=True)
    try:
        (Path(lote) / "lote-fila.pid").unlink()
    except OSError:
        pass


def fila_viva(lote):
    try:
        return vivo(int((Path(lote) / "lote-fila.pid").read_text()))
    except (OSError, ValueError):
        return False


# ---------------------------------------------------------------- simulação / registro
def simular(lote, fase, paralelo, opc, est=None):
    est = est or Estado(lote).le()
    vids = nomes(lote, est)
    print(f"SIMULAÇÃO · fase {fase} · {len(vids)} vídeo(s) · {paralelo} em paralelo · {opc['workers']} workers por render "
          f"({os.cpu_count()} núcleos) · nada será executado")
    if not vids:
        print("  (nenhum vídeo na pasta)")
        return
    if fase == "finais":
        print("  só roda para os vídeos aprovados (--aprovar 1,3,5 | --aprovar-todos)")
    etapas = FASES[fase]
    print("  fila (cada vídeo ocupa uma vaga; quando um termina, entra o próximo):")
    for i, n in enumerate(vids):
        pos = i if i < paralelo else None
        quando = f"vaga {i + 1}, começa já" if pos is not None else "espera uma vaga livre"
        v = est.get("videos", {}).get(n, {})
        feitas = [e for e in etapas if etapa_ok(lote, n, v, e)] if v else []
        pular = f" (já feitas: {', '.join(feitas)})" if feitas else ""
        print(f"  {i + 1:>2}. {n:<30} {quando:<26} {' > '.join(etapas)}{pular}")
    if fase == "preparar":
        print("  plano: se não houver plano.json, `plano_padrao.py <projeto> --formato reels-15|reels-30` "
              f"({'existe' if (AQUI / 'plano_padrao.py').exists() else 'AINDA NÃO EXISTE: a etapa falha com mensagem clara'})")
    print("  recorte da pessoa: só se o plano tiver cena `fundo` (nunca por padrão)")


def registra(lote, opc):
    """Cria/atualiza o estado com os vídeos da pasta (não apaga nada)."""
    est = Estado(lote)
    achados = {p.stem: p for p in acha_videos(lote)}
    combos = le_combinacoes(lote)
    dup = sorted(set(achados) & set(combos))
    if dup:
        raise SystemExit(f"✖ nome em dobro (vídeo solto e linha do {COMBINACOES}): {', '.join(dup)}")
    for nome, blocos in combos.items():                # pedido de junção, lido pelo juntar_blocos.py
        proj = Path(lote) / nome
        proj.mkdir(exist_ok=True)
        ped = proj / "blocos.pedido.json"
        novo = json.dumps(blocos, ensure_ascii=False, indent=1)
        feito = le(proj / "blocos.json") if (proj / "blocos.json").exists() else None
        trocado = [b[1] for b in (feito or []) if len(b) >= 4 and (not Path(b[1]).exists()
                   or [Path(b[1]).stat().st_size, int(Path(b[1]).stat().st_mtime)] != b[2:4])]
        if feito and (ped.exists() and ped.read_text(encoding="utf-8") != novo or trocado):
            motivo = f"o bloco {Path(trocado[0]).name} mudou" if trocado else "a combinação mudou"
            raise SystemExit(f"✖ {nome}: {motivo} depois de juntar. Dê um nome novo à linha "
                             f"ou mova a pasta {proj} para _backup/ (nada é apagado)")
        ped.write_text(novo, encoding="utf-8")

    def f(e):
        for nome, p in achados.items():
            v = e["videos"].setdefault(nome, {"etapas": {}})
            v["video"] = str(p)
            v.setdefault("etapas", {})
            (Path(lote) / nome).mkdir(exist_ok=True)
            if opc.get("dica_arquivo") and not (Path(lote) / nome / "dica.txt").exists():
                shutil.copy(opc["dica_arquivo"], Path(lote) / nome / "dica.txt")
        for nome, blocos in combos.items():
            v = e["videos"].setdefault(nome, {"etapas": {}})
            v["video"] = blocos[0][1]                  # fonte principal do corte = o gancho
            v["blocos"] = blocos
            v.setdefault("etapas", {})
    return est.muda(f)


def lista_aprovados(texto, vids):
    out = []
    for parte in texto.split(","):
        parte = parte.strip()
        if not parte:
            continue
        if parte.isdigit() and 1 <= int(parte) <= len(vids):
            out.append(vids[int(parte) - 1])
        elif parte in vids:
            out.append(parte)
        else:
            raise SystemExit(f"✖ \"{parte}\" não está na lista (1 a {len(vids)} ou o nome do vídeo)")
    return out


def aprova(lote, escolha, todos):
    est = Estado(lote).le()
    vids = nomes(lote, est)
    alvo = vids if todos else lista_aprovados(escolha, vids)
    recusados = []

    def f(e):
        for n in alvo:
            v = e["videos"].get(n)
            if v and fase_pronta(lote, n, v, "previas"):
                v["aprovado"] = True
                v["aprovado_em"] = time.time()
            else:
                recusados.append(n)
    Estado(lote).muda(f)
    ok = [n for n in alvo if n not in recusados]
    print(f"✓ aprovado(s): {', '.join(ok) or '—'}")
    if recusados:
        print(f"✖ sem prévia pronta (não aprovei): {', '.join(recusados)}")
    return not recusados


# ---------------------------------------------------------------- status / relatório
def fmt(seg):
    if seg is None:
        return "—"
    seg = int(round(seg))
    return f"{seg // 60}:{seg % 60:02d}"


def tempos(v):
    """Tempo (s) por coluna do relatório. O recorte sai da prévia/final (o montar mede)."""
    ets = v.get("etapas", {})
    t = {c: ets.get(c, {}).get("seg") for c in COLUNAS}
    rec = [ets.get(e, {}).get("recorte_s") for e in ("previa", "final")]
    rec = [r for r in rec if r]
    t["recorte"] = sum(rec) if rec else None
    return t


def situacao(lote, nome, v):
    ets = v.get("etapas", {})
    for e in ETAPAS:
        ev = ets.get(e, {})
        if ev.get("status") == "rodando":
            return f"rodando {e}"
    for fase in ("preparar", "previas", "finais"):
        if fase == "finais" and not v.get("aprovado"):
            break
        for e in FASES[fase]:
            if not etapa_ok(lote, nome, v, e):
                st = ets.get(e, {}).get("status")
                return f"{'FALHOU' if st == 'falhou' else 'PAROU' if st == 'morreu' else 'falta'} {e}"
    if etapa_ok(lote, nome, v, "export"):
        return "entregue"
    if fase_pronta(lote, nome, v, "previas") and not v.get("aprovado"):
        return "prévia pronta, aguarda aprovação"
    return "—"


def status(lote):
    est = Estado(lote).muda(lambda x: marca_mortos(x))
    vids = nomes(lote, est)
    print(f"LOTE {lote} · fila {'rodando' if fila_viva(lote) else 'parada'}")
    print(f" #  {'vídeo':<30} {'situação':<34} aprov. " + " ".join(f"{c[:6]:>6}" for c in COLUNAS))
    for i, n in enumerate(vids, 1):
        v = est["videos"].get(n, {"etapas": {}})
        t = tempos(v)
        print(f"{i:>2}  {n:<30} {situacao(lote, n, v):<34} {'sim' if v.get('aprovado') else '—':<6} "
              + " ".join(f"{fmt(t[c]):>6}" for c in COLUNAS))
        for e, ev in v.get("etapas", {}).items():
            if ev.get("status") in ("falhou", "morreu"):
                print(f"      ↳ {e}: {ev.get('status')} {ev.get('msg', '')}  (veja {Path(lote) / n / 'render.log'})")
    return est


def escreve_relatorio(lote):
    lote = Path(lote)
    est = Estado(lote).muda(lambda x: marca_mortos(x))
    vids = nomes(lote, est)
    L = [f"# Relatório do lote · {lote.name}", "", f"Gerado em {time.strftime('%Y-%m-%d %H:%M')} · {len(vids)} vídeo(s)", "",
         "| # | Vídeo | Situação | Duração | " + " | ".join(COLUNAS) + " | Total | Nota do portão |",
         "|---|---|---|---|" + "---|" * (len(COLUNAS) + 2)]
    soma = {c: 0.0 for c in COLUNAS}
    totais, atras = [], []
    for i, n in enumerate(vids, 1):
        v = est["videos"].get(n, {"etapas": {}})
        t = tempos(v)
        tot = sum(x for k, x in t.items() if x and k != "recorte")
        for c in COLUNAS:
            soma[c] += t[c] or 0
        nota = le(lote / n / "nota.json")
        ntxt = "—"
        if nota:
            ntxt = f"{nota.get('nota')} · {'PASSOU' if nota.get('passou') else 'REPROVOU'}"
            if not nota.get("passou"):
                ntxt += ": " + "; ".join(nota.get("reprovacoes", [])[:2])
        sit = situacao(lote, n, v)
        if sit != "entregue":
            atras.append((n, sit, next((f"{e}: {ev.get('msg')}" for e, ev in v.get("etapas", {}).items() if ev.get("status") in ("falhou", "morreu")), "")))
        if sit == "entregue":
            totais.append(tot)
        dur = le(lote / n / "corte.json").get("dur_corte")
        dtxt = f"{dur:.1f} s" + (" (blocos)" if v.get("blocos") else "") if dur else "—"
        L.append(f"| {i} | {n} | {sit} | {dtxt} | " + " | ".join(fmt(t[c]) for c in COLUNAS) + f" | {fmt(tot)} | {ntxt} |")
    L += ["", f"**Totais por etapa** (soma): " + " · ".join(f"{c} {fmt(soma[c])}" for c in COLUNAS if soma[c]),
          f"**Tempo total de máquina** (soma dos vídeos): {fmt(sum(sum(x for k, x in tempos(v).items() if x and k != 'recorte') for v in est['videos'].values()))}"]
    if totais:
        L.append(f"**Média por criativo entregue** ({len(totais)}): {fmt(sum(totais) / len(totais))}")
        dentro = sum(1 for x in totais if x <= META_S)
        L.append(f"**Meta do bruto ao export: {fmt(META_S)}** · {dentro} de {len(totais)} dentro da meta")
    motores = {}
    for v in est["videos"].values():
        m = next((ev.get("motor") for ev in (v.get("etapas", {}).get("final", {}), v.get("etapas", {}).get("previa", {})) if ev.get("motor")), None)
        if m:
            motores[m] = motores.get(m, 0) + 1
    if motores:
        L.append("**Motor de render:** " + " · ".join(f"{k} {n}" for k, n in sorted(motores.items())))
    L += ["", "Observação: o tempo do recorte já está dentro da prévia e do render final (coluna só mostra quanto dele foi).", "",
          "## O que falhou ou ficou para trás", ""]
    L += [f"- **{n}**: {s}" + (f" — {m}" if m else "") for n, s, m in atras] or ["- nada: todos entregues."]
    L += ["", "## Notas do portão", ""]
    for n in vids:
        nota = le(lote / n / "nota.json")
        if nota:
            L.append(f"- **{n}**: nota {nota.get('nota')}, {'PASSOU' if nota.get('passou') else 'REPROVOU'}"
                     + (": " + "; ".join(nota.get("reprovacoes", [])) if nota.get("reprovacoes") else ""))
    L.append("")
    if (lote / "notas-relatorio.md").exists():          # medição e observações escritas à mão: sobrevivem a cada regravação
        L += [(lote / "notas-relatorio.md").read_text(encoding="utf-8").rstrip(), ""]
    (lote / "relatorio-lote.md").write_text("\n".join(L), encoding="utf-8")
    folha(lote, vids)
    return lote / "relatorio-lote.md"


def folha(lote, vids):
    """Contact sheet das prévias (opcional): um quadro a ~1 s de cada saida/rascunho.mp4."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    quadros = []
    for n in vids:
        rasc = Path(lote) / n / "saida" / "rascunho.mp4"
        if not rasc.exists() or not shutil.which("ffmpeg"):
            continue
        jpg = Path(lote) / n / "saida" / "_folha.jpg"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(rasc), "-frames:v", "1", "-vf", "scale=270:480", str(jpg)])
        if r.returncode == 0 and jpg.exists():
            quadros.append((n, jpg))
    if not quadros:
        return None
    cols = min(6, len(quadros))
    linhas = (len(quadros) + cols - 1) // cols
    folha_ = Image.new("RGB", (cols * 280 + 10, linhas * 520 + 10), (20, 20, 20))
    d = ImageDraw.Draw(folha_)
    for i, (n, jpg) in enumerate(quadros):
        x, y = 10 + (i % cols) * 280, 10 + (i // cols) * 520
        folha_.paste(Image.open(jpg), (x, y))
        d.text((x, y + 485), f"{vids.index(n) + 1}. {n}"[:40], fill=(255, 255, 255))
        jpg.unlink()
    out = Path(lote) / "folha-lote.jpg"
    folha_.save(out, quality=88)
    return out


# ---------------------------------------------------------------- CLI
def parser():
    ap = argparse.ArgumentParser(description="Lote de criativos: fila de vídeos 9:16 (preparar, prévias, aprovar, finais).",
                                 formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog="Exemplo: lote_criativos.py --entrada ~/lote-x --preparar --paralelo 3")
    ap.add_argument("--entrada", "--lote", required=True, metavar="PASTA", help="pasta do lote (vídeos 9:16; cada um vira <pasta>/<nome>/)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--preparar", action="store_true", help="transcrever, corte, rosto e plano de cada vídeo")
    g.add_argument("--previas", action="store_true", help="prévia leve (meia resolução) de cada vídeo preparado")
    g.add_argument("--aprovar", metavar="1,3,5", help="aprova a lista das prévias (números do --status ou nomes)")
    g.add_argument("--aprovar-todos", action="store_true", help="aprova todas as prévias prontas")
    g.add_argument("--finais", action="store_true", help="render final, portão (nota.py) e export dos aprovados")
    g.add_argument("--status", action="store_true", help="tabela do lote: etapa, tempos, pid vivo/morto")
    g.add_argument("--relatorio", action="store_true", help="regrava relatorio-lote.md e folha-lote.jpg")
    g.add_argument("--simular", action="store_true", help="imprime o plano de execução (escolha a fase com --fase preparar|previas|finais)")
    g.add_argument("--_worker", action="store_true", help=argparse.SUPPRESS)
    g.add_argument("--_fila", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--fase", choices=list(FASES), default="preparar", help="fase a simular (com --simular)")
    ap.add_argument("--paralelo", type=int, default=3, help=f"vídeos ao mesmo tempo (padrão 3, teto {TETO_PARALELO})")
    ap.add_argument("--modo", choices=list(PERFIS), help="força o modo da máquina (padrão: modo.py decide pelo computador; "
                    "intermediario e basico usam só o motor nativo, encoder por software e menos vídeos ao mesmo tempo)")
    ap.add_argument("--formato", choices=FORMATOS, help="reels-15, reels-30 ou criativo-longo (40 a 80 s) do plano padrão (padrão: pela duração do corte)")
    ap.add_argument("--dica", help="marcas, produtos e nomes para a transcrição (ou ponha <pasta>/dica.txt)")
    ap.add_argument("--entrega", help="pasta de entrega (padrão <pasta>/entrega)")
    ap.add_argument("--nome", help="começo do nome dos arquivos entregues (padrão: nome da pasta do lote)")
    ap.add_argument("--motor", choices=["auto", "nativo", "hyperframes"], default="auto",
                    help="render: auto (padrão: ffmpeg nativo; hyperframes só se o plano pedir peça de vitrine), nativo ou hyperframes")
    ap.add_argument("--direcao", choices=["auto", "nenhuma"], default="auto",
                    help="auto (padrão): direção automática de densidade (direcao_auto.py), exigida pelo portão; nenhuma: só legenda e peças do plano padrão")
    ap.add_argument("--selo", metavar="PNG", help="selo de canto da marca no vídeo inteiro (ex.: o selo-video-escuro.png de Marca/Logo/ do negócio); "
                    "entra na prévia, antes do portão. Sem a opção, sem selo")
    ap.add_argument("--aqui", action="store_true", help="roda a fila neste terminal em vez de desacoplar (para nohup)")
    ap.add_argument("--video", help=argparse.SUPPRESS)
    ap.add_argument("--opc", help=argparse.SUPPRESS)
    return ap


def opcoes(a, lote):
    perf = perfil(a.modo)
    paralelo = max(1, min(a.paralelo, TETO_PARALELO, perf["paralelo_max"]))
    if a.paralelo > perf["paralelo_max"] and not (a._worker or a._fila):
        print(f"· modo {perf['modo']}: até {perf['paralelo_max']} vídeo(s) ao mesmo tempo")
    dica = a.dica
    if not dica and (lote / "dica.txt").exists():
        dica = (lote / "dica.txt").read_text(encoding="utf-8").strip().replace("\n", ", ")
    return {"lote": str(lote), "paralelo": paralelo, "workers": n_workers_render(paralelo), "formato": a.formato, "dica": dica, "motor": a.motor if perf["motor"] is None else perf["motor"], "direcao": a.direcao, "modo": perf["modo"],
            "entrega": str(Path(a.entrega).expanduser().resolve() if a.entrega else lote / "entrega"), "nome": a.nome,
            "selo": str(Path(a.selo).expanduser().resolve()) if a.selo else None}


def main(argv=None):
    a = parser().parse_args(argv)
    lote = Path(a.entrada).expanduser().resolve()
    if not lote.is_dir():
        sys.exit(f"✖ não achei a pasta do lote: {lote}")
    opc = opcoes(a, lote)
    if a.paralelo > TETO_PARALELO:
        print(f"· paralelo limitado a {TETO_PARALELO} (teto)")
    if a._worker:
        sys.exit(worker(lote, a.video, a.fase, json.loads(a.opc)))
    if a._fila:
        fila(lote, a.fase, opc["paralelo"], json.loads(a.opc))
        return
    if a.status:
        status(lote)
        return
    if a.relatorio:
        print(f"✓ {escreve_relatorio(lote)}")
        return
    if a.simular:
        simular(lote, a.fase, opc["paralelo"], opc)
        return
    if a.aprovar or a.aprovar_todos:
        sys.exit(0 if aprova(lote, a.aprovar, a.aprovar_todos) else 1)
    fase = "preparar" if a.preparar else "previas" if a.previas else "finais"
    import protocolo                                       # briefing do lote e plano de uma amostra aprovado antes das prévias
    protocolo.exige_lote(lote, fase)
    registra(lote, {})
    if fase == "preparar":
        if not acha_videos(lote) and not le_combinacoes(lote):
            sys.exit(f"✖ nenhum vídeo ({', '.join(sorted(EXT))}) nem {COMBINACOES} em {lote}")
    elif fase == "finais" and not any(v.get("aprovado") for v in Estado(lote).le()["videos"].values()):
        sys.exit("✖ nenhum vídeo aprovado. Veja as prévias e rode --aprovar 1,3,5 (ou --aprovar-todos).")
    if fila_viva(lote):
        sys.exit(f"· já há uma fila rodando neste lote (pid em {lote / 'lote-fila.pid'}). Acompanhe com --status.")
    if a.aqui:
        fila(lote, fase, opc["paralelo"], opc)
        return
    log = open(lote / "lote-fila.log", "a")
    p = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--_fila", "--entrada", str(lote), "--fase", fase,
                          "--paralelo", str(opc["paralelo"]), "--opc", json.dumps(opc)],
                         start_new_session=True, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
    print(f"✓ fila {fase} lançada (pid {p.pid}), {opc['paralelo']} em paralelo, {opc['workers']} workers por render.")
    print(f"  acompanhe: {sys.executable} {Path(__file__).resolve()} --entrada {lote} --status")
    print(f"  log da fila: {lote / 'lote-fila.log'} · log de cada vídeo: <projeto>/render.log")


if __name__ == "__main__":
    main()
