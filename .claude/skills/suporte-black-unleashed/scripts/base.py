#!/usr/bin/env python3
"""Base de suporte do BLACK UNLEASHED: baixa a versão atual e entrega o texto para a skill ler.

Uso (da raiz do cofre):
    python3 .claude/skills/suporte-black-unleashed/scripts/base.py indice
    python3 .claude/skills/suporte-black-unleashed/scripts/base.py ler <arquivo.md>

`indice` atualiza a base (o repositório privado joelbennz/black-unleashed, baixado para ~/.joelbennz/black-unleashed,
fora do cofre) e imprime o INDEX.md. Se não conseguir baixar (sem internet, convite ainda na fila, login do
GitHub por fazer), usa a base baixada antes ou a cópia que veio com o cofre, em _Sistema/Suporte/ (a mais nova
das duas), e avisa na primeira linha.
`ler` imprime um arquivo da mesma base que o último `indice` usou, sem baixar de novo, e repete o estado dele.
A primeira linha da saída é sempre o estado: `BASE: atual`, `BASE: baixada-antes (...)`,
`BASE: copia-do-cofre (...)` ou `BASE: nenhuma (...)`.
Só usa a biblioteca padrão do Python. Não grava nada dentro do cofre.
"""
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

ORIGEM = os.environ.get("BLACK_UNLEASHED_SUPORTE") or "https://github.com/joelbennz/black-unleashed.git"   # a variável é só para teste
COFRE = Path(__file__).resolve().parents[4]
COPIA = COFRE / "_Sistema" / "Suporte"
ESPERA = 60          # segundos; a pessoa está esperando uma resposta
TRAVA_VELHA = 600    # segundos; trava do Git mais antiga que isso sobrou de uma tentativa interrompida
# Antivírus que confere as conexões seguras: mesma regra em instalar.py, atualizar.py, orquestrador.py e content_unleashed.py (mudou uma, mude as cinco).
ERRO_CERTIFICADO = re.compile(r"SSL certificate problem|unable to get local issuer certificate|certificate verify failed|"
                              r"self[- ]signed certificate|OpenSSL verify result", re.I)
ERRO_REVOGACAO = re.compile(r"CRYPT_E_NO_REVOCATION_CHECK|CRYPT_E_REVOCATION_OFFLINE|revocation", re.I)


def casa_base():
    return Path(os.environ.get("BLACK_UNLEASHED_HOME") or Path.home() / ".black-unleashed")


def _achar(nome):
    """Acha o programa no PATH desta sessão ou no de um terminal aberto agora. Logo depois da instalação,
    a sessão do Claude ainda não enxerga o Git e o `gh` que acabaram de entrar."""
    achado = shutil.which(nome)
    if achado:
        return achado
    if os.name == "nt":
        partes = []
        try:
            import winreg
            for raiz, chave in ((getattr(winreg, "HKEY_LOCAL_" + "MAC" + "HINE"), r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
                                (winreg.HKEY_CURRENT_USER, "Environment")):
                try:
                    with winreg.OpenKey(raiz, chave) as k:
                        partes.append(os.path.expandvars(winreg.QueryValueEx(k, "Path")[0]))
                except OSError:
                    pass
        except ImportError:
            pass
        return shutil.which(nome, path=";".join(partes)) if partes else None
    return shutil.which(nome, path="/opt/homebrew/bin:/usr/local/bin:/usr/bin")


def _apagar(pasta):
    """Apaga uma pasta nossa, fora do cofre. No Windows o Git grava arquivos somente leitura: libera e tenta de novo."""
    def liberar(funcao, caminho, _erro):
        try:
            os.chmod(caminho, stat.S_IWRITE)
            funcao(caminho)
        except OSError:
            pass
    shutil.rmtree(pasta, onerror=liberar)
    return not pasta.exists()


def _matar(proc):
    """Encerra o Git e os processos que ele abriu (no Windows, o git.exe abre outros que seguram a saída)."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True, timeout=15)
        else:
            import signal
            os.killpg(proc.pid, signal.SIGKILL)
    except Exception:
        pass
    try:
        proc.kill()
    except Exception:
        pass


def git(*args, cwd=None):
    """Devolve (deu certo?, motivo curto, saída). Nunca pede senha nem abre janela: sem acesso, falha e segue.
    No GitHub usa a conta do `gh`, a mesma que a instalação conferiu."""
    exe = _achar("git")
    if not exe:
        return False, "o Git não está instalado", ""
    conta = []
    gh = _achar("gh")
    if gh:   # ignora o guarda-senhas da máquina (pode ter outra conta, ou abrir janela) e usa o login do gh
        conta = ["-c", "credential.https://github.com.helper=",
                 "-c", f'credential.https://github.com.helper=!"{Path(gh).as_posix()}" auth git-credential']
    ambiente = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", LC_ALL="C", LANG="C",
                    GIT_CEILING_DIRECTORIES=str(casa_base()))   # nunca sobe para um repositório de fora
    for sobra in ("GIT_ASKPASS", "SSH_ASKPASS", "GIT_DIR", "GIT_WORK_TREE"):
        ambiente.pop(sobra, None)
    extra = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}

    def uma(cfg):
        # A saída vai para arquivos, não para canos: um processo filho que sobrar não segura a conversa.
        with tempfile.TemporaryFile() as fora, tempfile.TemporaryFile() as erro:
            try:
                proc = subprocess.Popen(
                    [exe, "-c", "core.autocrlf=false", "-c", "core.longpaths=true", "-c", "core.symlinks=false", *cfg, *conta, *args],
                    cwd=cwd, stdout=fora, stderr=erro, stdin=subprocess.DEVNULL, env=ambiente, **extra)
            except OSError:
                return None, "o Git não respondeu", ""
            try:
                codigo = proc.wait(timeout=ESPERA)
            except subprocess.TimeoutExpired:
                _matar(proc)
                return None, "a internet não respondeu a tempo", ""
            fora.seek(0)
            erro.seek(0)
            return codigo, fora.read().decode("utf-8", "replace").strip(), erro.read().decode("utf-8", "replace").lower()

    codigo, saida, texto = uma([])
    if codigo is None:
        return False, saida, ""
    # Antivírus que confere as conexões seguras: o Git do Windows usa a lista de certificados própria e falha; tenta a do Windows
    # e, só se o erro for da conferência de revogação, a do Windows sem essa conferência.
    sem_revogacao = ["-c", "http.sslBackend=schannel", "-c", "http.schannelCheckRevoke=false"]
    tentativas = ([] if os.name != "nt" or codigo == 0 else
                  [["-c", "http.sslBackend=schannel"], sem_revogacao] if ERRO_CERTIFICADO.search(texto) else
                  [sem_revogacao] if ERRO_REVOGACAO.search(texto) else [])   # Git que já usa a lista do Windows: só a revogação
    if tentativas:
        for cfg in tentativas:
            novo = uma(cfg)
            if novo[0] is None:
                break
            codigo, saida, texto = novo
            if codigo == 0 or not ERRO_REVOGACAO.search(texto):
                break
    if codigo == 0:
        return True, "", saida
    if "not found" in texto or "403" in texto or "authentication" in texto or "could not read" in texto:
        return False, "esta conta do GitHub ainda não tem acesso à base, ou o login do GitHub não foi feito", saida
    if "could not resolve" in texto or "timed out" in texto or "failed to connect" in texto:
        return False, "sem internet", saida
    return False, "não foi possível baixar a base", saida


def _por_de_lado(pasta):
    """Tira do caminho uma pasta que não serve mais, sem apagar. Devolve se conseguiu."""
    try:
        pasta.rename(pasta.with_name(f"{pasta.name}.antiga-{time.strftime('%Y%m%d-%H%M%S')}"))
        return True
    except OSError:
        return False


def atualizar():
    """Baixa ou atualiza a base fora do cofre. Devolve (pasta ou None, motivo)."""
    casa = casa_base()
    pasta = casa / "suporte"
    try:
        casa.mkdir(parents=True, exist_ok=True)
    except OSError:
        return None, "não foi possível criar a pasta da base"
    if (pasta / ".git").is_dir():
        if not git("rev-parse", "--git-dir", cwd=pasta)[0]:
            _por_de_lado(pasta)                               # o que foi baixado antes está quebrado: baixa de novo
        else:
            agora = time.time()
            for trava in (pasta / ".git").rglob("*.lock"):     # sobra de uma tentativa interrompida
                try:
                    if agora - trava.stat().st_mtime > TRAVA_VELHA:
                        trava.unlink()
                except OSError:
                    pass
            ok, motivo, _ = git("fetch", "--quiet", "--depth=1", "origin", "main", cwd=pasta)
            if ok:
                ok, motivo, _ = git("reset", "--quiet", "--hard", "FETCH_HEAD", cwd=pasta)
            if not ok and not (pasta / "INDEX.md").is_file():
                return None, motivo
            return pasta, ("" if ok else motivo)              # falhou agora, mas há uma base baixada antes
    elif pasta.exists() and not _por_de_lado(pasta):
        return None, "não foi possível baixar a base"
    if pasta.exists():
        return None, "não foi possível baixar a base"
    provisoria = casa / "suporte.baixando"
    if provisoria.exists() and not _apagar(provisoria):      # sobra de um download interrompido (fora do cofre)
        provisoria = casa / f"suporte.baixando-{time.strftime('%Y%m%d-%H%M%S')}"
    ok, motivo, _ = git("clone", "--quiet", "--depth=1", ORIGEM, str(provisoria))
    if not ok:
        _apagar(provisoria)
        return None, motivo
    for _ in range(3):                                        # no Windows o antivírus pode segurar a pasta por um instante
        try:
            provisoria.rename(pasta)
            return pasta, ""
        except OSError:
            time.sleep(1)
    _apagar(provisoria)
    return None, "não foi possível baixar a base"


def _data(texto):
    try:
        return datetime.fromisoformat(texto.strip().replace("Z", "+00:00"))
    except ValueError:
        return None


def _copia_mais_nova(pasta):
    """A cópia que veio com o cofre é mais nova que a base baixada antes?"""
    try:
        m = re.search(r"^data: (\S+)$", (COPIA / "ORIGEM.txt").read_text(encoding="utf-8"), re.M)
    except OSError:
        return False
    da_copia = _data(m.group(1)) if m else None
    ok, _, saida = git("log", "-1", "--format=%cI", cwd=pasta)
    da_baixada = _data(saida) if ok else None
    try:
        return bool(da_copia and da_baixada and da_copia > da_baixada)
    except TypeError:
        return False


def escolher():
    """Para o `indice`. Devolve (pasta da base ou None, linha de estado)."""
    pasta, motivo = atualizar()
    tem_copia = (COPIA / "INDEX.md").is_file()
    if pasta and (pasta / "INDEX.md").is_file():
        if not motivo:
            return pasta, "BASE: atual"
        if not (tem_copia and _copia_mais_nova(pasta)):
            return pasta, f"BASE: baixada-antes ({motivo}; pode estar desatualizada)"
    if tem_copia:
        return COPIA, f"BASE: copia-do-cofre ({motivo or 'a base baixada não tem índice'}; pode estar desatualizada)"
    return None, f"BASE: nenhuma ({motivo or 'a base ainda não tem conteúdo'})"


def _arquivo_de_estado():
    return casa_base() / "suporte-estado.txt"


def guardar(pasta, estado):
    """Anota qual base o `indice` usou, para o `ler` usar a mesma e repetir o estado. Fora do cofre."""
    try:
        _arquivo_de_estado().write_text(("copia" if pasta == COPIA else "baixada") + "\n" + estado + "\n", encoding="utf-8")
    except OSError:
        pass


def retomar():
    """Para o `ler`: a base do último `indice`. Sem anotação, nunca afirma que a base está atual."""
    baixada = casa_base() / "suporte"
    try:
        qual, estado = _arquivo_de_estado().read_text(encoding="utf-8").splitlines()[:2]
    except (OSError, ValueError):
        qual, estado = "", ""
    pasta = {"copia": COPIA, "baixada": baixada}.get(qual)
    if pasta and estado.startswith("BASE: ") and (pasta / "INDEX.md").is_file():
        return pasta, estado
    if (baixada / "INDEX.md").is_file():
        return baixada, "BASE: baixada-antes (não foi conferida agora; pode estar desatualizada)"
    if (COPIA / "INDEX.md").is_file():
        return COPIA, "BASE: copia-do-cofre (não foi conferida agora; pode estar desatualizada)"
    return None, "BASE: nenhuma (rode `indice` primeiro)"


def ler_texto(arquivo):
    return arquivo.read_text(encoding="utf-8", errors="replace")


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ("indice", "ler"):
        print(__doc__)
        return 2
    if args[0] == "indice":
        pasta, estado = escolher()
        print(estado)
        if not pasta:
            return 1
        guardar(pasta, estado)
        print(ler_texto(pasta / "INDEX.md"))
        return 0
    if len(args) < 2 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.md", args[1]):
        print("Uso: base.py ler <arquivo.md> (só o nome do arquivo, como aparece no índice)")
        return 2
    pasta, estado = retomar()
    print(estado)
    if not pasta:
        return 1
    arquivo = pasta / args[1]
    try:
        dentro = (not arquivo.is_symlink()) and arquivo.is_file() and arquivo.resolve().parent == pasta.resolve()
    except OSError:
        dentro = False
    if not dentro:
        print(f"O arquivo {args[1]} não existe na base. Rode `indice` e use um nome da tabela.")
        return 1
    print(ler_texto(arquivo))
    return 0


if __name__ == "__main__":
    for fluxo in (sys.stdout, sys.stderr):                      # Windows: console em cp1252 quebra com acento
        try:
            fluxo.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
