#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compatibilidade: o BLACK UNLEASHED nao tem licenca anual.

O produto funciona sem ativacao, sem chave e sem expiracao.
Os comandos antigos continuam a responder:
    licenca.py ativar --email ... --chave ... --cofre .
    licenca.py estado --cofre .
"""
import sys


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    print("BLACK UNLEASHED: sem licenca anual. O produto funciona sem ativacao e nao expira.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
