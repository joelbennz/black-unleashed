"""Onde mora a mídia do cofre. Sem dependências: dá para rodar com qualquer python3.
A pasta de mídia fica ao lado do cofre e espelha os caminhos dele: a mídia de uma peça mora em
<midia>/02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/<nome-da-peça>/ com bruto/, trabalho/ e final/;
o dono joga o que chega em <midia>/00-Entrada/; os bancos ficam em <midia>/Bancos/; e o que as skills guardam
fora do cofre (código, zips, coletas, caches) fica em <midia>/_Sistema (a linha gemea_dir, chamada aqui de gêmea).
  caminhos.py midia                    -> pasta real da mídia
  caminhos.py gemea                    -> pasta do gemea_dir (código, zips, coletas, caches), ou vazio se não existir
  caminhos.py peca <arquivo.md>        -> a pasta de mídia de uma peça do cofre (cria bruto/, trabalho/ e final/)
  caminhos.py entrada                  -> a 00-Entrada da pasta de mídia
  caminhos.py 05-Midia/Banco-Estudio   -> o caminho real de um caminho lógico "05-Midia/..." (banco: em Bancos/)
  caminhos.py acervo | ativo <rel> | ensaio -> acervo pesado do estudio-video
Mídia: MIDIA_DIR ou ESTUDIO_MIDIA_DIR no ambiente (teste) → linha "midia_dir: <caminho>" (ou "pasta_midia:", a do produto)
em <cofre>/_Sistema/config.md, relativa ao cofre ou absoluta, aceita ~ → <cofre>/05-Midia.
Gêmea: GEMEA_DIR no ambiente → linha "gemea_dir: <caminho>" → None (a skill avisa e grava onde gravava antes).
Mesmo jeito de ler do ~/Agencia/fabrica-scripts/midia_dir.py e do banco_midia."""
import os
import re
import sys
from pathlib import Path


def _pecas_trocadas():
    """O módulo ao lado, carregado pelo arquivo: quem importa este aqui não pode ter o sys.path mexido (há dois montar.py)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("pecas_trocadas", Path(__file__).resolve().parent / "pecas_trocadas.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


PADRAO = "05-Midia"


def cofre():
    """Raiz do cofre: este arquivo mora em <cofre>/.claude/skills/estudio-video/scripts."""
    return Path(__file__).resolve().parent.parent.parent.parent.parent


def _chave(raiz, nomes):
    cfg = Path(raiz) / "_Sistema" / "config.md"
    if not cfg.exists():
        return None
    texto = cfg.read_text(encoding="utf-8")
    for nome in nomes:
        m = re.search(rf"^\s*-?\s*{nome}\s*:\s*`?([^`\n]+?)`?\s*$", texto, re.M)
        if m:
            return m.group(1).strip()
    return None


def _caminho(raiz, v):
    p = Path(v).expanduser()
    return p if p.is_absolute() else Path(raiz) / p


def midia(raiz=None, env=None):
    env = os.environ if env is None else env
    raiz = Path(raiz) if raiz else cofre()
    v = env.get("MIDIA_DIR") or env.get("ESTUDIO_MIDIA_DIR") or _chave(raiz, ("midia_dir", "pasta_midia")) or PADRAO
    return _caminho(raiz, v)


def gemea(raiz=None, env=None):
    env = os.environ if env is None else env
    raiz = Path(raiz) if raiz else cofre()
    v = env.get("GEMEA_DIR") or _chave(raiz, ("gemea_dir",))
    if not v:
        return None
    p = _caminho(raiz, v)
    return p if p.is_dir() else None


def real(caminho, raiz=None, env=None):
    """Troca o começo "05-Midia/" pela pasta real da mídia; relativo vira relativo ao cofre; o resto fica igual."""
    raiz = Path(raiz) if raiz else cofre()
    s = str(caminho)
    if s == PADRAO or s.startswith(PADRAO + "/"):
        if s == PADRAO:
            return midia(raiz, env)
        resto = s[len(PADRAO) + 1:]
        m = midia(raiz, env)
        if resto.startswith("Banco-"):   # banco: mora em <midia>/Bancos/; aceita o lugar antigo (raiz da mídia) se já estiver lá
            def lugar(r):
                return m / r if (m / r).exists() and not (m / "Bancos" / r).exists() else m / "Bancos" / r
            p = lugar(resto)
            novo = None if p.exists() else _pecas_trocadas().caminho_novo(resto)   # peça que saiu do banco: vale a que entrou no lugar
            return lugar(novo) if novo else p
        return m / resto
    return _caminho(raiz, s)


def entrada(raiz=None, env=None):
    """A 00-Entrada da pasta de mídia: onde o dono joga o que chega."""
    return midia(raiz, env) / "00-Entrada"


def peca(arquivo_md, raiz=None, env=None, criar=True):
    """Pasta de mídia de uma peça: o mesmo caminho do .md dela no cofre, sem o .md, dentro da pasta de mídia.
    02-Projetos/<Negocio>/<projeto>/4-Entregas/<tipo>/<peça>.md -> <midia>/02-Projetos/.../<peça>/ (bruto, trabalho, final)."""
    raiz = (Path(raiz) if raiz else cofre()).resolve()
    p = Path(arquivo_md).expanduser()
    p = (p if p.is_absolute() else raiz / p).resolve()   # resolve "..", atalhos e /tmp × /private/tmp antes de comparar
    rel = _rel_cofre(p, raiz)
    if rel is None or not rel.startswith("02-Projetos/") or not rel.endswith(".md"):
        raise SystemExit("✗ a peça tem de ser um arquivo .md dentro de 02-Projetos/ do cofre: " + str(arquivo_md))
    if criar and not p.is_file():
        raise SystemExit("✗ não achei o arquivo da peça (confira o nome): " + str(p))
    pasta = midia(raiz, env) / rel[:-3]
    if criar:
        for s in ("bruto", "trabalho", "final"):
            (pasta / s).mkdir(parents=True, exist_ok=True)
    return pasta


# ---------------------------------------------------------------- pesado na gêmea
# Gerador que faz prévia, render, recorte ou cache grava na gêmea; o cofre fica só com itens.json e índices.
# O itens.json continua guardando o caminho LÓGICO (como se estivesse no cofre: ".claude/skills/x/cardapio/previas/a.webm");
# pesado() diz onde o arquivo mora de verdade e acha() procura nos dois lugares (cofre primeiro, para o que ainda
# não mudou). Mapa (o mesmo dos tickets e):
#   01-Base/Cardapio/<resto>  -> <gêmea>/midia/cardapio/<resto>     (Bancos, previas, _backup, _testes)
#   .claude/skills/cardapio/  -> <gêmea>/caches/cardapio/          (o _cache de ensaio do gerador do cardápio)
#   .claude/skills/<resto>    -> <gêmea>/midia/<resto>              (estudio-video/<sub>/..., editor-reels/..., ...)
#   qualquer outro            -> <gêmea>/midia/_cofre/<caminho>
MAPA_GEMEA = (("01-Base/Cardapio/", "midia/cardapio/"), (".claude/skills/cardapio/", "caches/cardapio/"),
              (".claude/skills/", "midia/"), ("", "midia/_cofre/"))


def gemea_dir(raiz=None, env=None):
    """A gêmea, ou para com aviso claro. Gerador de coisa pesada usa esta: sem gêmea, NÃO grava pesado no cofre."""
    g = gemea(raiz, env)
    if not g:
        raise SystemExit("✗ sem pasta gêmea: falta 'gemea_dir: <caminho>' em _Sistema/config.md (ou GEMEA_DIR no ambiente)"
                         " ou a pasta não existe. Nada pesado foi gravado no cofre; crie a gêmea e rode de novo.")
    return g


def _rel_cofre(caminho, raiz):
    p = Path(caminho)
    if p.is_absolute():
        try:
            return p.relative_to(raiz).as_posix()
        except ValueError:
            return None
    return p.as_posix()


def pesado(caminho, raiz=None, env=None):
    """Caminho lógico do cofre (relativo ou absoluto dentro dele) -> onde ele mora na gêmea. Não cria nada.
    Caminho que já está fora do cofre volta igual."""
    raiz = Path(raiz) if raiz else cofre()
    rel = _rel_cofre(caminho, raiz)
    if rel is None:
        return Path(caminho)
    g = gemea_dir(raiz, env)
    for de, para in MAPA_GEMEA:
        if rel == de.rstrip("/") or rel.startswith(de):
            return g / (para + rel[len(de):]).rstrip("/")


def logico(caminho, raiz=None, env=None):
    """Inverso do pesado(): caminho na gêmea (ou no cofre) -> texto relativo ao cofre, para gravar no itens.json."""
    raiz = Path(raiz) if raiz else cofre()
    p = Path(caminho)
    rel = _rel_cofre(p, raiz)
    if rel is not None:
        return rel
    g = gemea(raiz, env)
    if g:
        try:
            rg = p.relative_to(g).as_posix()
        except ValueError:
            rg = None
        if rg is not None:
            for de, para in sorted(MAPA_GEMEA, key=lambda m: -len(m[1])):   # o mais específico primeiro
                if rg == para.rstrip("/") or rg.startswith(para):
                    return (de + rg[len(para):]).rstrip("/")
    return str(p)


def acha(caminho, raiz=None, env=None):
    """Onde o arquivo lógico existe hoje: no cofre (ainda não mudou) ou na gêmea. None se em nenhum."""
    raiz = Path(raiz) if raiz else cofre()
    p = Path(caminho)
    no_cofre = p if p.is_absolute() else raiz / p
    if no_cofre.exists():
        return no_cofre
    if gemea(raiz, env):
        g = pesado(caminho, raiz, env)
        if g.exists():
            return g
    return None


# ---------------------------------------------------------------- acervo pesado do estudio-video
# Binário da skill que não é texto (modelo .tflite, trilhas, ensaios de efeito) mora em <acervo>/<mesma-subpasta>.
# <acervo>: ESTUDIO_ACERVO_DIR no ambiente → "estudio_acervo_dir: <caminho>" no _Sistema/config.md → <gêmea>/midia/estudio-video
# → None. ativo() procura primeiro no acervo e cai no caminho antigo (dentro da skill) se o arquivo ainda estiver lá:
# assim nada quebra antes, durante ou depois de mover, nem no cofre do aluno sem gêmea.
SKILL_REL = ".claude/skills/estudio-video"


def estudio_acervo_dir(raiz=None, env=None):
    env = os.environ if env is None else env
    raiz = Path(raiz) if raiz else cofre()
    v = env.get("ESTUDIO_ACERVO_DIR") or _chave(raiz, ("estudio_acervo_dir",))
    if v:
        return _caminho(raiz, v)
    g = gemea(raiz, env)
    return g / "midia" / "estudio-video" if g else None


def ativo(rel, raiz=None, env=None):
    """'modelos/x.tflite' (relativo à skill) -> onde o arquivo existe: acervo primeiro, skill depois.
    Se não existir em nenhum, devolve o caminho no acervo (ou na skill, sem acervo) para a mensagem de erro."""
    raiz = Path(raiz) if raiz else cofre()
    na_skill = raiz / SKILL_REL / rel
    a = estudio_acervo_dir(raiz, env)
    if a and (a / rel).exists():
        return a / rel
    if na_skill.exists():
        return na_skill
    return a / rel if a else na_skill


def ensaio(raiz=None, env=None):
    """Pasta de ensaio dos efeitos (efeitos/_teste): no acervo; sem acervo, a de sempre dentro da skill."""
    raiz = Path(raiz) if raiz else cofre()
    a = estudio_acervo_dir(raiz, env)
    return a / "efeitos" / "_teste" if a else raiz / SKILL_REL / "efeitos" / "_teste"


def _teste():
    import tempfile
    falhas = 0
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        c, g = t / "cofre", t / "gemea"
        (c / "_Sistema").mkdir(parents=True)
        (c / "_Sistema/config.md").write_text("# Config\n")

        def ok(nome, cond):
            nonlocal falhas
            falhas += not cond
            print(("✅" if cond else "❌"), nome)
        try:
            gemea_dir(c, {})
            ok("sem chave -> para", False)
        except SystemExit:
            ok("sem chave -> para com aviso (não grava no cofre)", True)
        (c / "_Sistema/config.md").write_text(f"gemea_dir: {g}\n")
        try:
            gemea_dir(c, {})
            ok("chave com pasta que não existe -> para", False)
        except SystemExit:
            ok("chave com pasta que não existe -> para", True)
        g.mkdir()
        ok("chave -> gêmea", gemea_dir(c, {}) == g)
        ok("GEMEA_DIR vence a chave", gemea_dir(c, {"GEMEA_DIR": str(t)}) == t)
        casos = [("01-Base/Cardapio/Bancos/_previas/a.webm", g / "midia/cardapio/Bancos/_previas/a.webm"),
                 ("01-Base/Cardapio/_backup", g / "midia/cardapio/_backup"),
                 (".claude/skills/estudio-video/premium/cardapio/previas/x/y.jpg",
                  g / "midia/estudio-video/premium/cardapio/previas/x/y.jpg"),
                 (".claude/skills/cardapio/_cache", g / "caches/cardapio/_cache"),
                 (".claude/skills/editor-reels/cardapio/clips/a.webm", g / "midia/editor-reels/cardapio/clips/a.webm"),
                 ("02-Projetos/z.mp4", g / "midia/_cofre/02-Projetos/z.mp4")]
        for rel, esperado in casos:
            ok(f"pesado {rel}", pesado(rel, c, {}) == esperado and pesado(c / rel, c, {}) == esperado)
            ok(f"logico volta {rel}", logico(esperado, c, {}) == rel)
        ok("fora do cofre fica igual", pesado("/tmp/x.mp4", c, {}) == Path("/tmp/x.mp4"))
        r = "01-Base/Cardapio/previas/p.png"
        ok("acha: nenhum -> None", acha(r, c, {}) is None)
        pesado(r, c, {}).parent.mkdir(parents=True)
        pesado(r, c, {}).write_text("g")
        ok("acha: só na gêmea", acha(r, c, {}) == pesado(r, c, {}))
        (c / r).parent.mkdir(parents=True)
        (c / r).write_text("c")
        ok("acha: cofre vence (ainda não mudou)", acha(r, c, {}) == c / r)
        # acervo do estudio-video
        sk = c / ".claude/skills/estudio-video"
        (sk / "modelos").mkdir(parents=True)
        (sk / "modelos/m.tflite").write_text("velho")
        ok("acervo padrão = gêmea/midia/estudio-video", estudio_acervo_dir(c, {}) == g / "midia/estudio-video")
        ok("ativo: só na skill -> caminho antigo", ativo("modelos/m.tflite", c, {}) == sk / "modelos/m.tflite")
        (g / "midia/estudio-video/modelos").mkdir(parents=True)
        (g / "midia/estudio-video/modelos/m.tflite").write_text("novo")
        ok("ativo: no acervo -> acervo", ativo("modelos/m.tflite", c, {}) == g / "midia/estudio-video/modelos/m.tflite")
        ok("ESTUDIO_ACERVO_DIR vence", estudio_acervo_dir(c, {"ESTUDIO_ACERVO_DIR": str(t)}) == t)
        ok("ensaio no acervo", ensaio(c, {}) == g / "midia/estudio-video/efeitos/_teste")
        ok("pesado(_teste) == ensaio (mesma árvore)", pesado(sk / "efeitos/_teste", c, {}) == ensaio(c, {}))
        (c / "_Sistema/config.md").write_text(f"gemea_dir: {g}\nestudio_acervo_dir: {t / 'outro'}\n")
        ok("chave estudio_acervo_dir", estudio_acervo_dir(c, {}) == t / "outro")
        (c / "_Sistema/config.md").write_text(f"midia_dir: {t / 'm'}\n")
        (t / "m").mkdir()
        ok("banco lógico -> Bancos/ na pasta de mídia", real("05-Midia/Banco-Estudio/sons", c, {}) == t / "m/Bancos/Banco-Estudio/sons")
        (t / "m/Banco-Velho").mkdir()
        ok("banco no lugar antigo continua achado", real("05-Midia/Banco-Velho", c, {}) == t / "m/Banco-Velho")
        ok("entrada", entrada(c, {}) == t / "m/00-Entrada")
        (c / "02-Projetos/N/P.OF-x/4-Entregas/Anuncios").mkdir(parents=True)
        (c / "02-Projetos/N/P.OF-x/4-Entregas/Anuncios/2027-11-16-a.md").write_text("x")
        try:
            peca("02-Projetos/../../fora/x.md", c, {})
            ok("peça com .. para fora do cofre -> para", False)
        except SystemExit:
            ok("peça com .. para fora do cofre -> para", True)
        try:
            peca("02-Projetos/N/P.OF-x/4-Entregas/Anuncios/nao-existe.md", c, {})
            ok("peça que não existe -> para, sem criar pasta", False)
        except SystemExit:
            ok("peça que não existe -> para, sem criar pasta", not (t / "m/02-Projetos/N/P.OF-x/4-Entregas/Anuncios/nao-existe").exists())
        pm = peca("02-Projetos/N/P.OF-x/4-Entregas/Anuncios/2027-11-16-a.md", c, {})
        ok("pasta da peça espelha o cofre, com bruto, trabalho e final",
           pm.resolve() == (t / "m/02-Projetos/N/P.OF-x/4-Entregas/Anuncios/2027-11-16-a").resolve() and all((pm / s).is_dir() for s in ("bruto", "trabalho", "final")))
        (c / "_Sistema/config.md").write_text("# sem chaves\n")
        ok("sem gêmea e sem chave -> None", estudio_acervo_dir(c, {}) is None)
        ok("sem acervo: ativo cai na skill", ativo("modelos/m.tflite", c, {}) == sk / "modelos/m.tflite")
        ok("sem acervo: ensaio na skill", ensaio(c, {}) == sk / "efeitos/_teste")
    return falhas


if __name__ == "__main__":
    a = sys.argv[1:] or ["midia"]
    if a[0] == "--teste":
        sys.exit(1 if _teste() else 0)
    if a[0] == "pesado":
        print(pesado(a[1]))
    elif a[0] == "acervo":
        print(estudio_acervo_dir() or "")
    elif a[0] == "ativo":
        print(ativo(a[1]))
    elif a[0] == "ensaio":
        print(ensaio())
    elif a[0] == "midia":
        print(midia())
    elif a[0] == "entrada":
        print(entrada())
    elif a[0] == "peca":
        if len(a) < 2:
            sys.exit("uso: caminhos.py peca <arquivo .md da peça>")
        print(peca(a[1]))
    elif a[0] == "gemea":
        g = gemea()
        print(g or "")
        if not g:
            sys.exit("⚠ sem pasta gêmea (falta gemea_dir: no _Sistema/config.md ou a pasta não existe): grave onde gravava antes.")
    else:
        print(real(a[0]))
