#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BLACK UNLEASHED UNLOCKED · ativador.
Uso: python unlock.py   (pede a chave)   ou   python unlock.py "A-TUA-CHAVE"
"""
import hashlib, hmac, os, sys, zipfile, io

MAGIC = b"BMENC1"
HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "unlocked.enc")
OUT = os.path.join(HERE, "UNLOCKED")

def derive(chave, salt):
    return hashlib.pbkdf2_hmac("sha256", chave.encode("utf-8"), salt, 200000, dklen=32)

def stream(key, nonce, n):
    out = bytearray(); c = 0
    while len(out) < n:
        out += hmac.new(key, nonce + c.to_bytes(8, "big"), hashlib.sha256).digest()
        c += 1
    return bytes(out[:n])

def main():
    chave = sys.argv[1].strip() if len(sys.argv) > 1 else input("Chave UNLOCKED: ").strip()
    if not os.path.isfile(ENC):
        print("Ficheiro unlocked.enc nao encontrado nesta pasta."); sys.exit(1)
    raw = open(ENC, "rb").read()
    if raw[:6] != MAGIC:
        print("Ficheiro invalido."); sys.exit(1)
    salt, nonce, tag = raw[6:22], raw[22:38], raw[38:70]
    ct = raw[70:]
    key = derive(chave, salt)
    if not hmac.compare_digest(hmac.new(key, b"tag" + salt + nonce + ct, hashlib.sha256).digest(), tag):
        print("Chave invalida. O pacote ZERO CENSURA so abre com a chave do bump UNLOCKED."); sys.exit(1)
    pt = bytes(a ^ b for a, b in zip(ct, stream(key, nonce, len(ct))))
    os.makedirs(OUT, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(pt)) as z:
        z.extractall(OUT)
    print("UNLOCKED ativado em: " + OUT)
    print("Le UNLOCKED/00-LEIA-ME.md e segue os passos para o OpenBot e o agentes.chat.")
    print("Agora es 100% ZERO CENSURA.")

if __name__ == "__main__":
    main()
