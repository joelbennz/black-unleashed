#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Licenca anual do BLACK UNLEASHED.

Ativa e verifica a licenca de 12 meses deste computador.

    licenca.py ativar  --email cliente@x.com --chave BU-XXXX-XXXX-XXXX --cofre .
    licenca.py estado  --cofre .

A chave e a que aparece na area de membros (dashboard) ou no e-mail da compra.
O ficheiro licenca.json fica na raiz do cofre e nunca e tocado pelas atualizacoes.
"""
import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

SERVIDOR = os.environ.get("BLACK_UNLEASHED_SERVIDOR", "https://blackunleashed.nexacosintelligence.com").rstrip("/")
FICHEIRO = "licenca.json"


class Erro(Exception):
    pass


def fetch(url, tempo=30):
    req = urllib.request.Request(url, headers={"User-Agent": "black-unleashed-licenca", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=tempo) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.read()
        except Exception:
            raise Erro(f"servidor respondeu {e.code}")
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
            ctx = ssl._create_unverified_context()
            with urllib.request.urlopen(req, timeout=tempo, context=ctx) as r:
                return r.read()
        raise Erro(f"sem ligacao ao servidor ({type(e).__name__})")


def cofre_de(texto):
    c = Path(texto).expanduser().resolve()
    if not (c / "CLAUDE.md").is_file() or not (c / "_Sistema").is_dir():
        raise Erro(f"A pasta {c} nao parece ser o cofre do BLACK UNLEASHED.")
    return c


def consultar(email, chave):
    q = urllib.parse.urlencode({"email": email, "chave": chave})
    dados = json.loads(fetch(f"{SERVIDOR}/api/licenca?{q}").decode("utf-8"))
    if not dados.get("ok") or not isinstance(dados.get("licenca"), dict):
        raise Erro(dados.get("error") or "chave ou e-mail invalidos")
    return dados["licenca"]


def data_pt(iso):
    try:
        return datetime.fromisoformat(iso.replace("Z", "+00:00")).strftime("%d/%m/%Y")
    except Exception:
        return iso or "sem data"


def gravar(lic, caminho):
    tmp = caminho.with_name(caminho.name + ".novo")
    tmp.write_text(json.dumps(lic, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, caminho)


def cmd_ativar(args):
    cofre = cofre_de(args.cofre)
    email = (args.email or "").strip().lower()
    chave = (args.chave or "").strip().upper()
    if not email or not chave:
        raise Erro("usa --email e --chave (a chave esta na area de membros).")
    lic = consultar(email, chave)
    lic["verificada_em"] = datetime.now().astimezone().isoformat(timespec="seconds")
    lic["servidor"] = SERVIDOR
    gravar(lic, cofre / FICHEIRO)
    if lic.get("status") == "expirada":
        print(f"BLACK UNLEASHED: licenca encontrada para {lic.get('email')}, mas EXPIROU em {data_pt(lic.get('expira_em'))}.")
        print("Renova na area de membros: " + SERVIDOR + "/dashboard")
        return 2
    print(f"BLACK UNLEASHED: licenca ativada para {lic.get('email')} · valida ate {data_pt(lic.get('expira_em'))}.")
    print("A atualizacao semanal confere a licenca sozinha. Expirada, avisa e para.")
    return 0


def cmd_estado(args):
    cofre = cofre_de(args.cofre)
    p = cofre / FICHEIRO
    if not p.is_file():
        print("BLACK UNLEASHED: licenca anual ainda nao ativada neste computador.")
        print("Ativa na area de membros (/dashboard) com o comando mostrado la.")
        return 1
    lic = json.loads(p.read_text(encoding="utf-8"))
    expira = lic.get("expira_em", "")
    valida = False
    try:
        valida = datetime.fromisoformat(expira.replace("Z", "+00:00")).timestamp() >= datetime.now().timestamp()
    except Exception:
        pass
    print(f"Titular: {lic.get('email')} · plano: {lic.get('plano')}")
    print(f"Chave: {lic.get('chave')} · estado: {'valida' if valida else 'EXPIRADA'} ate {data_pt(expira)}")
    print(f"Ultima verificacao: {lic.get('verificada_em', 'nunca')}")
    return 0 if valida else 2


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Licenca anual do BLACK UNLEASHED")
    sub = ap.add_subparsers(dest="comando", required=True)
    a = sub.add_parser("ativar")
    a.add_argument("--email", required=True)
    a.add_argument("--chave", required=True)
    a.add_argument("--cofre", default=".")
    e = sub.add_parser("estado")
    e.add_argument("--cofre", default=".")
    args = ap.parse_args()
    try:
        return {"ativar": cmd_ativar, "estado": cmd_estado}[args.comando](args)
    except Erro as ex:
        print(f"BLACK UNLEASHED: {ex}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
