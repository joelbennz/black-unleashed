#!/usr/bin/env python3
"""Ticket de suporte do BLACK UNLEASHED: envia o pedido ao suporte humano e mostra os tickets da conta.

Uso (da raiz do cofre):
    python3 .claude/skills/suporte-black-unleashed/scripts/ticket.py abrir --categoria <cat> --assunto "..." --texto "..." [--passo "..."] --mostrar
    python3 .claude/skills/suporte-black-unleashed/scripts/ticket.py abrir --categoria <cat> --assunto "..." --texto "..." [--passo "..."]
    python3 .claude/skills/suporte-black-unleashed/scripts/ticket.py meus

Categorias: instalacao, acesso, atualizacao, editor-de-video, uso, financeiro.
`abrir --mostrar` imprime o que seria enviado e não envia nada ao suporte: é o que a pessoa lê antes de dizer que pode.
`abrir` envia: a conta do GitHub, o código embaralhado deste computador (os mesmos do registro da instalação), o sistema,
a versão, o assunto, o texto e a conferência da instalação. O e-mail não vai: do nosso lado vale o e-mail da compra.
A primeira linha da saída é sempre o estado: `TICKET: aberto · número N`, `TICKET: não enviado (motivo)` ou `TICKETS: N`.
Só usa a biblioteca padrão do Python. Não grava nada no cofre.
"""
import argparse
import json
import os
import platform
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

COFRE = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(COFRE / ".claude" / "skills" / "instalar-black-unleashed" / "scripts"))
sys.dont_write_bytecode = True
import instalar  # noqa: E402  (o código do computador e a leitura do registro têm de ser os mesmos da instalação)

TICKETS_URL = os.environ.get("BLACK_UNLEASHED_TICKETS") or "https://spnciftcgogqufojcrxi.supabase.co/functions/v1/tickets"
CATEGORIAS = ("instalacao", "acesso", "atualizacao", "editor-de-video", "uso", "financeiro")
FORMULARIO = "blackunleashed.nexacosintelligence.com/suporte"
PRAZO = "normalmente em até 24 horas, de segunda a sexta, em horário comercial"
HUMANO = f"Se o seu caso precisar de uma pessoa, a resposta chega {PRAZO}."
PELO_FORMULARIO = f"Pelo formulário, use o e-mail da compra: a resposta chega nele, {PRAZO}."


def conta():
    d = instalar.ler_json(instalar.arquivo_da_compra(), {}) or {}
    return str(d.get("github_user") or "").strip().lower()


def conferencia():
    """A conferência da instalação, como texto. Se não rodar, o pedido vai sem ela."""
    try:
        r = subprocess.run([sys.executable, str(COFRE / ".claude" / "skills" / "instalar-black-unleashed" / "scripts" / "instalar.py"), "conferir", "--cofre", str(COFRE)],
                           capture_output=True, text=True, timeout=240, encoding="utf-8", errors="replace",
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        return (r.stdout or "").strip()[:15000]
    except (OSError, subprocess.TimeoutExpired):
        return ""


def chamar(rota, corpo):
    """(código da resposta, dados) · ('indisponivel', {}) quando o nosso lado ou a internet falham."""
    teste = os.environ.get("BLACK_UNLEASHED_TICKETS_TESTE")   # só para teste: finge a resposta, sem rede
    if teste:
        return "ok", json.loads(teste)
    try:
        req = urllib.request.Request(f"{TICKETS_URL}/{rota}", data=json.dumps(corpo).encode("utf-8"), method="POST",
                                     headers={"content-type": "application/json", "user-agent": "black-unleashed-suporte"})
        with instalar._abrir(req, 60) as resp:
            return "ok", json.loads(resp.read().decode("utf-8"))
    except Exception:
        return "indisponivel", {}


def cmd_abrir(a):
    login = conta()
    texto = (a.texto if a.texto is not None else sys.stdin.read()).strip()
    assunto = " ".join((a.assunto or "").split())
    if a.categoria not in CATEGORIAS or not assunto or not texto:
        print("TICKET: não enviado (falta categoria válida, assunto ou texto)")
        return 1
    if not login:
        print(f"TICKET: não enviado (este computador não tem o registro da instalação; o pedido vai pelo formulário, em {FORMULARIO})")
        print(PELO_FORMULARIO)
        return 1
    corpo = {"source": "skill", "login": login, "unleashed": instalar.codigo_do_computador(),
             "category": a.categoria, "os": f"{platform.system()} {platform.release()}"[:60],
             "version": instalar.versao_do(COFRE) or "", "step": " ".join((a.passo or "").split())[:200],
             "subject": assunto[:200], "body": texto[:20000], "diagnostic": "" if a.sem_conferencia else conferencia()}
    if a.mostrar:
        print("TICKET: prévia (nada foi enviado ao suporte)")
        print(f"Categoria: {corpo['category']}\nSistema: {corpo['os']}\nVersão: {corpo['version'] or 'não informada'}\nPasso: {corpo['step'] or 'não informado'}")
        print(f"Assunto: {corpo['subject']}\n\n{corpo['body']}")
        print("\nVai junto: a conta do GitHub desta instalação, o código embaralhado deste computador e a conferência da instalação"
              + (" (abaixo)." if corpo["diagnostic"] else " (não consegui rodar a conferência; o pedido vai sem ela)."))
        if corpo["diagnostic"]:
            print("\n" + corpo["diagnostic"])
        print("\nA resposta chega no e-mail da compra. " + HUMANO)
        return 0
    estado, r = chamar("open", corpo)
    cod = r.get("code") if estado == "ok" else "indisponivel"
    if cod == "created" and r.get("number"):
        print(f"TICKET: aberto · número {r['number']}")
        print("Chega agora, no e-mail da compra, a confirmação com esse número. A resposta do suporte chega nesse mesmo e-mail. " + HUMANO)
        return 0
    motivo = {"no_install": f"este computador não está no registro da instalação desta conta; envie o pedido pelo formulário, em {FORMULARIO}",
              "rate_limited": f"esta conta já abriu o limite de pedidos nas últimas 24 horas; responda o e-mail de um pedido aberto ou tente amanhã",
              "invalid": "o pedido saiu incompleto (categoria, assunto ou texto)",
              "indisponivel": f"não consegui falar com o suporte agora (internet ou nosso lado). Antes de enviar de novo, veja se chegou no e-mail da compra a mensagem \"Recebemos o seu pedido\": se chegou, o pedido foi aberto. Se não chegou em alguns minutos, tente de novo ou use o formulário, em {FORMULARIO}"}
    print("TICKET: não enviado (" + motivo.get(cod, motivo["indisponivel"]) + ")")
    if cod in ("no_install", "indisponivel"):   # os dois mandam ao formulário: o prazo sai escrito, para não ser redigido de cabeça
        print(PELO_FORMULARIO)
    return 1


def cmd_meus(a):
    login = conta()
    if not login:
        print("TICKETS: não consegui ver (este computador não tem o registro da instalação)")
        return 1
    estado, r = chamar("mine", {"login": login, "unleashed": instalar.codigo_do_computador()})
    if estado != "ok" or r.get("code") != "ok":
        print("TICKETS: não consegui ver (" + ("este computador não está no registro desta conta" if r.get("code") == "no_install" else "sem resposta do suporte agora") + ")")
        return 1
    lista = r.get("tickets") or []
    print(f"TICKETS: {len(lista)}")
    nomes = {"new": "recebido", "waiting_approval": "em atendimento", "waiting_customer": "respondido, esperando você", "closed": "fechado"}
    for t in lista:
        print(f"\n#{t.get('number')} · {nomes.get(t.get('status'), t.get('status'))} · aberto em {str(t.get('created_at'))[:10]} · {t.get('subject')}")
        ult = t.get("last_reply") or {}
        if ult.get("body"):
            print(f"Última resposta ({str(ult.get('at'))[:10]}):\n{ult['body']}")
    return 0


def main():
    for fluxo in (sys.stdout, sys.stderr):   # Windows: a janela do PowerShell não mostra acento sem isto
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Ticket de suporte do BLACK UNLEASHED")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("abrir")
    p.add_argument("--categoria", required=True)
    p.add_argument("--assunto", required=True)
    p.add_argument("--texto")
    p.add_argument("--passo", default="")
    p.add_argument("--mostrar", action="store_true")
    p.add_argument("--sem-conferencia", action="store_true")
    sub.add_parser("meus")
    a = ap.parse_args()
    sys.exit({"abrir": cmd_abrir, "meus": cmd_meus}[a.cmd](a))


if __name__ == "__main__":
    main()
