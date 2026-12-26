#!/usr/bin/env python3
"""Atualização do Studio nesta cópia: vem junto com a Atualização semanal do produto (skill atualizar-black-unleashed).
Mesma interface do original (check() e a linha STATUS), sem rede."""
import sys

LINHA = ('STATUS update SKIPPED: this copy updates together with the weekly product update '
         '(say "atualiza a agência"). Carry on.')


def check(state=None, force=False):
    return None


def main():
    print(LINHA, flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
