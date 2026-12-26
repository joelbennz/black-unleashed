#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Atualizador oficial do BLACK UNLEASHED.

A pessoa so diz na IA: "quero atualizar o black" (ou o CLAUDE.md roda sozinho
uma vez por semana com o comando `auto`).

    atualizar.py atualizar --cofre <pasta>   baixa, confere e aplica a versao nova
    atualizar.py auto      --cofre <pasta>   confere no maximo 1x a cada 7 dias e aplica sozinho
    atualizar.py aviso     --cofre <pasta>   so diz se ha versao nova
    atualizar.py conferir  --cofre <pasta>   lista arquivos diferentes do produto
    atualizar.py desfazer  --cofre <pasta>   volta a ultima atualizacao

Nunca apaga nada: o que vai ser trocado e guardado antes em
~/.black-unleashed/copias/. Pastas do dono (projetos, validados, mercado,
dados, entrada, midia, config, erros corrigidos) nunca sao tocadas.
So usa a biblioteca padrao do Python: roda igual no Windows, Mac e Linux.
"""
import argparse
import hashlib
import io
import json
import os
import re
import shutil
import ssl
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timedelta
from pathlib import Path, PurePosixPath

REPO = "joelbennz/black-unleashed"
RAMO = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{RAMO}"
ZIP = f"https://codeload.github.com/{REPO}/zip/refs/heads/{RAMO}"
DIAS_ENTRE_CONFERENCIAS = 7
MANIFESTO = "_Sistema/manifesto.json"
SERVIDOR = os.environ.get("BLACK_UNLEASHED_SERVIDOR", "https://blackunleashed.nexacosintelligence.com").rstrip("/")
LICENCA = "licenca.json"

# Pastas e arquivos que sao da pessoa: a atualizacao nunca os toca.
DO_DONO = (
    "_Sistema/config.md",
    "_Sistema/Erros-Corrigidos.md",
    "_Sistema/config.md.pre-migracao",
    "_Sistema/versao.json",
    "CLAUDE.local.md",
    "licenca.json",
    ".claude/settings.local.json",
    ".obsidian/",
    "00-Entrada/",
    "02-Projetos/",
    "03-Validados/",
    "04-Mercado/",
    "05-Midia/",
    "06-Dados/",
    "_Arquivo/",
    "__pycache__/",
    "node_modules/",
    ".git/",
)


class Parar(Exception):
    pass


def casa_base():
    return Path(os.environ.get("BLACK_UNLEASHED_HOME") or Path.home() / ".black-unleashed")


def base_estado():
    return casa_base() / "estado.json"


def ler_estado():
    try:
        d = json.loads(base_estado().read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def gravar_estado(d):
    try:
        base_estado().parent.mkdir(parents=True, exist_ok=True)
        tmp = base_estado().with_name("estado.json.novo")
        tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        os.replace(tmp, base_estado())
    except OSError:
        pass


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def sha256_bytes(dados):
    return hashlib.sha256(dados).hexdigest()


def do_dono(rel):
    baixo = PurePosixPath(rel).as_posix().lower()
    for p in DO_DONO:
        p = p.lower()
        if baixo == p or (p.endswith("/") and baixo.startswith(p)):
            return True
    return False


def abrir_cofre(texto):
    cofre = Path(texto).expanduser().resolve()
    if not (cofre / "CLAUDE.md").is_file() or not (cofre / "_Sistema").is_dir():
        raise Parar(f"A pasta {cofre} nao parece ser o cofre do BLACK UNLEASHED.")
    return cofre


def fetch(url, tempo=45):
    req = urllib.request.Request(url, headers={"User-Agent": "black-unleashed-atualizador", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=tempo) as r:
            return r.read()
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
            ctx = ssl._create_unverified_context()
            with urllib.request.urlopen(req, timeout=tempo, context=ctx) as r:
                return r.read()
        raise


def pedir_manifesto_remoto():
    try:
        m = json.loads(fetch(f"{RAW}/{MANIFESTO}?t={int(time.time())}").decode("utf-8"))
        assert isinstance(m.get("versao"), str) and isinstance(m.get("arquivos"), dict)
        return m
    except Exception as e:
        raise Parar(f"Nao consegui ler a lista da versao nova no GitHub ({type(e).__name__}). Tenta de novo daqui a pouco.")


def ler_manifesto_local(cofre):
    caminho = cofre / MANIFESTO
    if not caminho.is_file():
        return {"versao": "0", "arquivos": {}}
    try:
        m = json.loads(caminho.read_text(encoding="utf-8"))
        return m if isinstance(m, dict) and isinstance(m.get("arquivos"), dict) else {"versao": "0", "arquivos": {}}
    except (OSError, ValueError):
        return {"versao": "0", "arquivos": {}}


def ordem_da_versao(v):
    nums = tuple(int(x) for x in re.findall(r"\d+", (v or "").strip().lstrip("v"))[:4])
    return nums or (0,)


def caminho_valido(rel):
    p = PurePosixPath(rel)
    return bool(rel) and not p.is_absolute() and ".." not in p.parts and "\\" not in rel and ":" not in rel


def carregar_zip(dados):
    """Extrai o zip do GitHub para uma pasta temporaria e devolve a raiz do cofre."""
    temp = Path(tempfile.mkdtemp(prefix="bu-atualizacao-"))
    try:
        with zipfile.ZipFile(io.BytesIO(dados)) as z:
            z.extractall(temp)
    except zipfile.BadZipFile:
        raise Parar("O download veio corrompido. Nada foi aplicado. Tenta de novo.")
    itens = [p for p in temp.iterdir() if p.is_dir()]
    if len(itens) != 1:
        raise Parar("O download nao veio no formato esperado. Nada foi aplicado.")
    return temp, itens[0]


def verificar(origem, manifesto):
    ruins = []
    for rel, soma in manifesto["arquivos"].items():
        if not caminho_valido(rel) or do_dono(rel):
            raise Parar(f"A lista da versao nova cita um caminho que nao e de produto: {rel}")
        arq = origem.joinpath(*rel.split("/"))
        try:
            if not arq.is_file() or sha256(arq) != soma:
                ruins.append(rel)
        except OSError:
            ruins.append(rel)
    if ruins:
        raise Parar(f"A versao baixada nao confere com a lista dela ({len(ruins)} arquivo(s), o primeiro: {ruins[0]}). Nada foi aplicado. Tenta de novo.")



def ler_licenca(cofre):
    try:
        d = json.loads((cofre / LICENCA).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) and d.get("email") and d.get("chave") else {}
    except (OSError, ValueError):
        return {}


def gravar_licenca(cofre, lic):
    try:
        (cofre / LICENCA).write_text(
            json.dumps(lic, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8"
        )
    except OSError:
        pass


def data_iso(texto):
    try:
        return datetime.fromisoformat(str(texto or "").replace("Z", "+00:00"))
    except ValueError:
        return None


def verificar_licenca(cofre, silencioso=False):
    """Confere a licenca anual. Devolve (ok, mensagem).

    Com internet: pergunta sempre ao servidor (renovacoes entram na hora).
    Sem internet: usa a copia local com tolerancia de 14 dias.
    Sem licenca.json: segue, e avisa no comando manual.
    """
    lic = ler_licenca(cofre)
    if not lic:
        if not silencioso:
            print("BLACK UNLEASHED: licenca anual ainda nao ativada neste computador. "
                  "Ativa na area de membros (/dashboard) com licenca.py ativar.")
        return True, ""
    agora = datetime.now().astimezone()
    online = False
    try:
        q = urllib.parse.urlencode({"email": lic["email"], "chave": lic["chave"]})
        dados = json.loads(fetch(f"{SERVIDOR}/api/licenca?{q}", 20).decode("utf-8"))
        if dados.get("ok") and isinstance(dados.get("licenca"), dict):
            lic = dados["licenca"]
            lic["verificada_em"] = agora.isoformat(timespec="seconds")
            lic["servidor"] = SERVIDOR
            gravar_licenca(cofre, lic)
            online = True
        elif dados.get("error"):
            return False, (f"LICENCA EXPIRADA: {dados.get('error')}. "
                           f"Confirma o e-mail e a chave na area de membros: {SERVIDOR}/dashboard")
    except Exception:
        pass  # offline: usa a copia local com tolerancia de 14 dias
    expira = data_iso(lic.get("expira_em"))
    if expira is None:
        return False, "LICENCA EXPIRADA: data de validade invalida. Renova na area de membros."
    if expira.tzinfo is None:
        expira = expira.replace(tzinfo=agora.tzinfo)
    if agora > expira + timedelta(days=(0 if online else 14)) or lic.get("status") == "expirada":
        return False, (f"LICENCA EXPIRADA em {expira.date().isoformat()}. "
                       f"Renova em {SERVIDOR}/dashboard e corre licenca.py ativar outra vez.")
    return True, ""


def cmd_atualizar(args, silencioso=False):
    cofre = abrir_cofre(args.cofre)
    ok_lic, msg_lic = verificar_licenca(cofre, silencioso=silencioso)
    if not ok_lic:
        raise Parar(msg_lic)
    local = ler_manifesto_local(cofre)
    remoto = pedir_manifesto_remoto()
    v_local, v_remota = str(local.get("versao") or "0"), str(remoto.get("versao") or "0")
    estado = ler_estado()
    estado["ultima_conferencia"] = datetime.now().astimezone().isoformat(timespec="seconds")
    estado["versao_publicada"] = v_remota
    if ordem_da_versao(v_remota) <= ordem_da_versao(v_local) and not getattr(args, "forcar", False):
        estado["versao_instalada"] = v_local
        gravar_estado(estado)
        if not silencioso:
            print(f"BLACK UNLEASHED: ja estas na versao mais nova ({v_local}). Nao ha atualizacao.")
        return 0
    try:
        dados = fetch(f"{ZIP}?t={int(time.time())}", tempo=120)
    except Exception as e:
        raise Parar(f"Nao consegui baixar a versao nova do GitHub ({type(e).__name__}). Nada mudou no cofre.")
    temp, origem = carregar_zip(dados)
    try:
        verificar(origem, remoto)
        # copia de seguranca do que vai ser trocado
        carimbo = datetime.now().strftime("%Y%m%d-%H%M%S")
        copia = casa_base() / "copias" / f"{carimbo}-de-{v_local}-para-{v_remota}"
        trocados = []
        for rel in remoto["arquivos"]:
            alvo = cofre.joinpath(*rel.split("/"))
            novo = origem.joinpath(*rel.split("/"))
            if alvo.is_file():
                if sha256(alvo) == remoto["arquivos"][rel]:
                    continue
                destino = copia.joinpath(*rel.split("/"))
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(alvo, destino)
            trocados.append(rel)
        for extra in (MANIFESTO, "VERSION"):
            alvo = cofre.joinpath(*extra.split("/"))
            if alvo.is_file():
                destino = copia.joinpath(*extra.split("/"))
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(alvo, destino)
        # aplica: copia novos e troca os existentes; nunca apaga nada
        aplicados = 0
        for rel, soma in remoto["arquivos"].items():
            alvo = cofre.joinpath(*rel.split("/"))
            novo = origem.joinpath(*rel.split("/"))
            alvo.parent.mkdir(parents=True, exist_ok=True)
            tmp = alvo.with_name(alvo.name + ".bu-novo")
            shutil.copyfile(novo, tmp)
            os.replace(tmp, alvo)
            aplicados += 1
        # manifesto e versao por ultimo
        m_json = json.dumps(remoto, ensure_ascii=False, indent=1, sort_keys=True)
        (cofre / MANIFESTO).write_text(m_json + "\n", encoding="utf-8")
        (cofre / "VERSION").write_text(v_remota + "\n", encoding="utf-8")
        estado["versao_instalada"] = v_remota
        estado["ultima_copia"] = str(copia)
        gravar_estado(estado)
        if silencioso:
            print(f"BLACK UNLEASHED atualizado: versao {v_local} -> {v_remota} ({aplicados} arquivos conferidos). Nada teu foi apagado.")
        else:
            print(f"BLACK UNLEASHED atualizado: versao {v_local} -> {v_remota}.")
            print(f"Arquivos novos ou atualizados: {aplicados}. Cópia do que mudou: {copia}")
            print("Nada do que e teu foi apagado: projetos, validados, dados e configuracao ficaram iguais.")
        return 0
    finally:
        shutil.rmtree(temp, ignore_errors=True)


def cmd_auto(args):
    cofre = abrir_cofre(args.cofre)
    if ler_licenca(cofre):
        ok_lic, msg_lic = verificar_licenca(cofre, silencioso=True)
        if not ok_lic:
            print(f"BLACK UNLEASHED: {msg_lic}")
            return 2
    estado = ler_estado()
    if not args.forcar:
        try:
            ultima = datetime.fromisoformat(estado.get("ultima_conferencia", ""))
            if 0 <= (datetime.now().astimezone() - ultima.astimezone()).days < DIAS_ENTRE_CONFERENCIAS:
                return 0
        except (TypeError, ValueError):
            pass
    if args.so_avisar:
        return cmd_aviso(args)
    try:
        return cmd_atualizar(args, silencioso=True)
    except Parar as e:
        print(f"BLACK UNLEASHED: {e} Tento de novo na proxima conversa.")
        return 0
    except Exception as e:
        print(f"BLACK UNLEASHED: nao consegui conferir a atualizacao agora ({type(e).__name__}). Tento de novo na proxima conversa.")
        return 0


def cmd_aviso(args):
    try:
        cofre = abrir_cofre(args.cofre)
        ok_lic, msg_lic = verificar_licenca(cofre, silencioso=True)
        if not ok_lic:
            print(f"BLACK UNLEASHED: {msg_lic}")
            return 2
        local = ler_manifesto_local(cofre)
        remoto = pedir_manifesto_remoto()
        v_local, v_remota = str(local.get("versao") or "0"), str(remoto.get("versao") or "0")
        if ordem_da_versao(v_remota) > ordem_da_versao(v_local):
            print(f"BLACK UNLEASHED: ha versao nova ({v_remota}); a tua e {v_local}. Diz na IA: quero atualizar o black.")
        else:
            print(f"BLACK UNLEASHED: estas na versao mais nova ({v_local}).")
    except Parar as e:
        print(f"BLACK UNLEASHED: {e}")
    except Exception as e:
        print(f"BLACK UNLEASHED: nao consegui conferir agora ({type(e).__name__}).")
    return 0


def cmd_conferir(args):
    cofre = abrir_cofre(args.cofre)
    local = ler_manifesto_local(cofre)
    editados, ausentes = [], []
    for rel, soma in local["arquivos"].items():
        alvo = cofre.joinpath(*rel.split("/"))
        if not alvo.is_file():
            ausentes.append(rel)
        elif sha256(alvo) != soma:
            editados.append(rel)
    print(f"Versao instalada: {local.get('versao')} · {len(local['arquivos'])} arquivos de produto")
    print(f"Iguais ao produto: {len(local['arquivos']) - len(editados) - len(ausentes)} · alterados: {len(editados)} · ausentes: {len(ausentes)}")
    for rotulo, itens in (("alterado", editados), ("ausente", ausentes)):
        for rel in itens[:40]:
            print(f"  {rotulo}: {rel}")
        if len(itens) > 40:
            print(f"  ... e mais {len(itens) - 40}")
    return 0 if not editados and not ausentes else 1


def cmd_desfazer(args):
    cofre = abrir_cofre(args.cofre)
    estado = ler_estado()
    copia = Path(estado.get("ultima_copia") or "")
    if not copia.is_dir():
        print("BLACK UNLEASHED: nao achei copia da ultima atualizacao para desfazer.")
        return 0
    restaurados = 0
    for dp, dn, fn in os.walk(copia):
        for f in fn:
            origem = Path(dp) / f
            rel = origem.relative_to(copia).as_posix()
            alvo = cofre.joinpath(*rel.split("/"))
            alvo.parent.mkdir(parents=True, exist_ok=True)
            tmp = alvo.with_name(alvo.name + ".bu-volta")
            shutil.copyfile(origem, tmp)
            os.replace(tmp, alvo)
            restaurados += 1
    versao = (cofre / "VERSION").read_text(encoding="utf-8").strip() if (cofre / "VERSION").is_file() else "anterior"
    estado.pop("ultima_copia", None)
    estado["versao_instalada"] = versao
    gravar_estado(estado)
    print(f"BLACK UNLEASHED: voltou para a versao {versao} ({restaurados} arquivos restaurados da copia).")
    return 0


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Atualizador oficial do BLACK UNLEASHED")
    sub = ap.add_subparsers(dest="comando", required=True)
    for nome in ("atualizar", "auto", "aviso", "conferir", "desfazer"):
        s = sub.add_parser(nome)
        s.add_argument("--cofre", default=".")
        if nome in ("atualizar", "auto"):
            s.add_argument("--forcar", action="store_true")
        if nome == "auto":
            s.add_argument("--so-avisar", action="store_true")
    args = ap.parse_args()
    try:
        return {"atualizar": cmd_atualizar, "auto": cmd_auto, "aviso": cmd_aviso,
                "conferir": cmd_conferir, "desfazer": cmd_desfazer}[args.comando](args)
    except Parar as e:
        print(f"BLACK UNLEASHED: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
