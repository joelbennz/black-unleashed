#!/usr/bin/env python3
"""content_unleashed.py · instala o Content Unleashed dentro do cofre do BLACK UNLEASHED (skill instalar-content-unleashed).

  python3 content_unleashed.py direito     confere, pela conta do GitHub, se a pessoa tem o Content Unleashed
  python3 content_unleashed.py instalar    só com o direito confirmado: baixa as peças do repositório e aplica no cofre
  python3 content_unleashed.py conferir    diz se o Content Unleashed está instalado neste cofre e em que versão

Rode da raiz do cofre (ou passe --cofre). No Windows, `python` no lugar de `python3`.
Só biblioteca padrão. Nunca apaga nada do cofre: o que for trocado vai antes para _backup/.
Pode rodar de novo: reaplicar é como se atualiza o Content Unleashed.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Antivírus que confere as conexões seguras (Avast, Kaspersky, ESET…) põe o certificado dele só na lista do Windows.
# A mesma regra está em instalar.py, atualizar.py, base.py (suporte), orquestrador.py e content_unleashed.py: mudou uma, mude as cinco.
ERRO_CERTIFICADO = re.compile(r"SSL certificate problem|unable to get local issuer certificate|certificate verify failed|"
                              r"self[- ]signed certificate|OpenSSL verify result", re.I)
ERRO_REVOGACAO = re.compile(r"CRYPT_E_NO_REVOCATION_CHECK|CRYPT_E_REVOCATION_OFFLINE|revocation", re.I)

REPO = "joelbennz/black-unleashed"
_teste = os.environ.get("CONTENT_UNLEASHED_REPO") or ""   # só para o ensaio, e só dentro das duas organizações do produto
if _teste in ("black-unleashed-dev/content-unleashed", "joelbennz/black-unleashed"):
    REPO = _teste


def sair(msg, cod=1):
    print(msg, flush=True)
    sys.exit(cod)


def achar_gh():
    gh = shutil.which("gh")
    if gh:
        return gh
    cands = []
    if os.name == "nt":
        for base in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), os.environ.get("LOCALAPPDATA")):
            if base:
                cands += [Path(base) / "GitHub CLI" / "gh.exe", Path(base) / "Programs" / "GitHub CLI" / "gh.exe"]
    else:
        cands = [Path(p) / "gh" for p in ("/opt/homebrew/bin", "/usr/local/bin", str(Path.home() / ".local" / "bin"))]
    for c in cands:
        if c.exists():
            return str(c)
    return None


def rodar(cmd, tempo=120):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=tempo)
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except subprocess.TimeoutExpired:
        return 124, "", "tempo esgotado"
    except OSError as e:
        return 127, "", str(e)


def cofre_de(arg):
    c = Path(arg or ".").expanduser().resolve()
    if not ((c / "02-Projetos").is_dir() and (c / "_Sistema").is_dir() and (c / ".claude" / "agents").is_dir()):
        sair("ERRO: rode da raiz do cofre do BLACK UNLEASHED (a pasta com 02-Projetos, _Sistema e .claude).", 2)
    return c


def direito(silencioso=False):
    gh = achar_gh()
    if not gh:
        sair("ACESSO: não conferido. O GitHub CLI (gh) não foi encontrado. Ele vem com a instalação do BLACK UNLEASHED: rode a instalação primeiro.", 2)
    cod, _, _ = rodar([gh, "auth", "status"], 40)
    if cod != 0:
        sair("ACESSO: não conferido. Este computador não está ligado à sua conta do GitHub. Rode a instalação do BLACK UNLEASHED (ela faz o login) e tente de novo.", 2)
    cod, nome, err = rodar([gh, "api", f"repos/{REPO}", "--jq", ".full_name"], 40)
    if cod == 0 and nome:
        if not silencioso:
            print("ACESSO: ok. A sua conta do GitHub tem o Content Unleashed.")
        return gh
    if "404" in err or "Not Found" in err:
        sair("ACESSO: sem o Content Unleashed. A sua conta do GitHub não tem acesso a ele.\n"
             "O acesso ao Content Unleashed vai para a mesma conta do GitHub do BLACK UNLEASHED, sem convite novo. "
             "Peça ao Claude para dizer qual conta do GitHub está ligada neste computador e confira se é a mesma do BLACK UNLEASHED. "
             "Se for a mesma e o Content Unleashed está no seu pacote, fale com o suporte. Nada foi baixado.", 3)
    sair(f"ACESSO: não conferido (falha de rede ou do GitHub): {err[:200] or 'sem detalhe'}. Tente de novo em alguns minutos. Nada foi baixado.", 4)


def cmd_direito(a):
    direito()


def cmd_instalar(a):
    c = cofre_de(a.cofre)
    gh = direito(silencioso=True)
    print("ACESSO: ok.", flush=True)
    tmp = Path(tempfile.mkdtemp(prefix="content-unleashed-"))
    try:
        destino = tmp / "pacote"
        cod, _, err = rodar([gh, "repo", "clone", REPO, str(destino), "--", "--depth", "1", "--quiet"], 300)
        # Windows com antivírus que confere as conexões: o Git usa a lista de certificados própria e falha. Tenta a do Windows
        # e, só se o erro for da conferência de revogação, a do Windows sem essa conferência (o `-c` do clone vale já no download).
        sem_revogacao = ["-c", "http.sslBackend=schannel", "-c", "http.schannelCheckRevoke=false"]
        tentativas = ([] if cod == 0 or os.name != "nt" else
                      [["-c", "http.sslBackend=schannel"], sem_revogacao] if ERRO_CERTIFICADO.search(err or "") else
                      [sem_revogacao] if ERRO_REVOGACAO.search(err or "") else [])   # Git que já usa a lista do Windows: só a revogação
        if tentativas:
            for extra in tentativas:
                shutil.rmtree(destino, ignore_errors=True)
                cod, _, err = rodar([gh, "repo", "clone", REPO, str(destino), "--", "--depth", "1", "--quiet", *extra], 300)
                if cod == 0 or not ERRO_REVOGACAO.search(err or ""):
                    break
        if cod != 0:
            sair(f"ERRO: não consegui baixar as peças do Content Unleashed: {err[:300] or 'sem detalhe'}. Nada foi mudado no cofre.", 4)
        aplicar = destino / "instalador" / "aplicar.py"
        if not aplicar.exists() or not (destino / "cofre").is_dir() or not (destino / "lista.json").exists() or not (destino / "VERSION").exists():
            sair("ERRO: o pacote baixado está incompleto (falta instalador/aplicar.py, cofre/, lista.json ou VERSION). Nada foi mudado no cofre.", 4)
        print(f"Peças baixadas: Content Unleashed {(destino / 'VERSION').read_text(encoding='utf-8').strip()}.", flush=True)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        r = subprocess.run([sys.executable, str(aplicar), "--cofre", str(c)], env=env)
        if r.returncode != 0:
            sair("ERRO: a aplicação das peças no cofre não terminou. Leia a mensagem acima.", r.returncode)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def cmd_conferir(a):
    c = cofre_de(a.cofre)
    marca = c / "06-Dados" / "Content-Unleashed" / "instalacao.json"
    if marca.exists() and (c / "_Sistema" / "Content-Unleashed" / "CLAUDE.md").exists() and (c / ".claude" / "skills" / "alya" / "SKILL.md").exists():
        d = json.loads(marca.read_text(encoding="utf-8"))
        faltam = [r for r in d.get("produto", []) if not (c / r).is_file()]
        if faltam:
            sair(f"O Content Unleashed {d.get('versao')} está instalado, mas faltam {len(faltam)} arquivos (ex.: {faltam[0]}). Rode a instalação de novo.", 1)
        midia = c.parent / "Content-Unleashed-Midia"
        print(f"Content Unleashed {d.get('versao')} instalado em {d.get('quando')}, sobre o BLACK UNLEASHED {d.get('black_unleashed')}.")
        print(f"Pasta de mídia: {midia} ({'ok' if midia.is_dir() else 'não existe: rode a instalação de novo'}).")
        return
    sair("O Content Unleashed não está instalado neste cofre.", 1)


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Instala o Content Unleashed no cofre do BLACK UNLEASHED")
    ap.add_argument("--cofre")
    sp = ap.add_subparsers(dest="cmd", required=True)
    for nome in ("direito", "instalar", "conferir"):
        sp.add_parser(nome)
    a = ap.parse_args()
    {"direito": cmd_direito, "instalar": cmd_instalar, "conferir": cmd_conferir}[a.cmd](a)


if __name__ == "__main__":
    main()
