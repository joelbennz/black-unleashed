#!/usr/bin/env python3
"""Raio-x de uma página a partir do HTML: título, SEO básico, headings, copy
visível, pixels de rastreio, player de vídeo, plataforma de checkout, scripts
externos e links de saída.

Uso:
  python3 analisa_lp.py <arquivo.html | https://url> [...]

Com URL, baixa o HTML cru (sem executar JavaScript), que é o que um robô de
busca simples lê. Para a versão renderizada, salve a página pelo navegador ou
use o captura_pagina.js. Só biblioteca padrão.
"""
import re
import sys
import urllib.request
from html import unescape

PIXELS = {
    "Meta Pixel (fbq)": r"fbq\(|connect\.facebook\.net",
    "Google Analytics/GTAG": r"gtag\(|googletagmanager\.com/gtag",
    "Google Tag Manager": r"googletagmanager\.com/gtm\.js|GTM-[A-Z0-9]+",
    "TikTok Pixel": r"analytics\.tiktok\.com|ttq\.",
    "Kwai Pixel": r"s\d?\.kwai|kwaiq",
    "Taboola": r"taboola",
    "Outbrain": r"outbrain",
    "Hotjar": r"hotjar",
    "Clarity": r"clarity\.ms",
    "UTMify": r"utmify",
    "Voluum/Redtrack": r"voluum|redtrack",
    "OneSignal": r"onesignal",
    "PostHog": r"posthog",
}
PLAYERS = {
    "VTurb/ConverteAI": r"vturb|converteai|scripts\.converteai\.net",
    "PandaVideo": r"pandavideo|player-vz-",
    "Vimeo": r"player\.vimeo\.com",
    "YouTube": r"youtube\.com/embed|youtu\.be|youtube-nocookie",
    "Wistia": r"wistia",
    "JWPlayer": r"jwplayer",
    "HLS m3u8": r"[^\"'\s]+\.m3u8",
    "MP4 direto": r"https?://[^\"'\s]+\.mp4",
}
CHECKOUTS = {
    "Hotmart": r"hotmart",
    "Kiwify": r"kiwify",
    "Monetizze": r"monetizze",
    "Eduzz": r"eduzz|sun\.eduzz",
    "Ticto": r"ticto",
    "Braip": r"braip",
    "PerfectPay": r"perfectpay",
    "CartPanda": r"cartpanda",
    "Payt": r"payt\.",
    "Yampi": r"yampi",
    "Stripe": r"stripe\.com",
    "Doppus": r"doppus",
    "Lastlink": r"lastlink",
    "WhatsApp": r"wa\.me/|api\.whatsapp\.com",
}


def baixa(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (analisa_lp.py)", "Accept-Language": "pt-BR,pt;q=0.9"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="ignore")


def visible_text(html):
    h = re.sub(r"<script.*?</script>", " ", html, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", "\n", h)
    h = unescape(h)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in h.split("\n")]
    return "\n".join(ln for ln in lines if ln)


def hits(html, table):
    out = []
    for name, pat in table.items():
        found = re.findall(pat, html, flags=re.I)
        if found:
            sample = ""
            if name in ("HLS m3u8", "MP4 direto") or "-" in str(found[0]):
                uniq = sorted({f if isinstance(f, str) else f[0] for f in found})[:4]
                sample = " | ".join(uniq)
            out.append(f"{name} ({len(found)}x) {sample}".strip())
    return out


def meta(html, chave):
    out = []
    for tag in re.findall(r"<meta[^>]+>", html, re.I):
        if re.search(r"(?:name|property)=[\"']%s[\"']" % re.escape(chave), tag, re.I):
            m = re.search(r"content=[\"'](.*?)[\"']", tag, re.S | re.I)
            if m:
                out.append(unescape(m.group(1).strip()))
    return out


def report(origem):
    html = baixa(origem) if origem.startswith("http") else open(origem, encoding="utf-8", errors="ignore").read()
    print("=" * 90)
    print("ORIGEM:", origem, f"({len(html):,} bytes)")
    print("=" * 90)

    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    print("TITLE:", unescape(t.group(1).strip()) if t else "(sem title)")
    lang = re.search(r"<html[^>]*\slang=[\"']?([^\"'\s>]+)", html, re.I)
    print("LANG:", lang.group(1) if lang else "(sem lang)")

    print("\n-- SEO NO HTML CRU --")
    for rotulo, chave in (("robots", "robots"), ("googlebot", "googlebot"), ("description", "description"),
                          ("og:title", "og:title"), ("og:image", "og:image"), ("twitter:card", "twitter:card")):
        v = meta(html, chave)
        print(f"  {rotulo}: {' | '.join(x[:200] for x in v) if v else '(ausente)'}")
    can = re.findall(r"<link[^>]+rel=[\"']canonical[\"'][^>]*>", html, re.I)
    print("  canonical:", " | ".join(re.search(r"href=[\"']([^\"']+)", c).group(1) for c in can if re.search(r"href=", c)) or "(ausente)")
    print("  dados estruturados (ld+json):", len(re.findall(r"application/ld\+json", html, re.I)))
    print("  h1 no HTML cru:", len(re.findall(r"<h1[\s>]", html, re.I)))

    heads = re.findall(r"<h([1-3])[^>]*>(.*?)</h\1>", html, re.S | re.I)
    if heads:
        print("\n-- HEADINGS --")
        for lvl, txt in heads[:40]:
            clean = re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", txt))).strip()
            if clean:
                print(f"  h{lvl}: {clean[:200]}")

    print("\n-- RASTREAMENTO --")
    for h in hits(html, PIXELS) or ["(nenhum detectado no HTML cru)"]:
        print("  " + h)
    ids = sorted(set(re.findall(r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d+)['\"]", html)))
    if ids:
        print("  Pixel IDs:", ", ".join(ids))
    ids = sorted(set(re.findall(r"(GTM-[A-Z0-9]{4,})", html)))
    if ids:
        print("  GTM IDs:", ", ".join(ids))
    ids = sorted(set(re.findall(r"(G-[A-Z0-9]{6,}|UA-\d{4,}-\d+|AW-\d{6,})", html)))
    if ids:
        print("  Google IDs:", ", ".join(ids))

    print("\n-- PLAYER DE VIDEO --")
    for h in hits(html, PLAYERS) or ["(nenhum detectado)"]:
        print("  " + h)

    print("\n-- CHECKOUT, PLATAFORMA E CONTATO --")
    for h in hits(html, CHECKOUTS) or ["(nenhum detectado)"]:
        print("  " + h)

    srcs = sorted({s for s in re.findall(r"<script[^>]+src=[\"']([^\"']+)[\"']", html, re.I)})
    if srcs:
        print("\n-- SCRIPTS EXTERNOS --")
        for s in srcs[:30]:
            print("  " + s[:160])

    links = sorted({h for h in re.findall(r"href=[\"'](https?://[^\"']+)[\"']", html, re.I)})
    ext = [l for l in links if not re.search(r"fonts\.|gstatic|jquery|cdn|\.css|\.js", l)]
    if ext:
        print("\n-- LINKS DE SAIDA --")
        for l in ext[:30]:
            print("  " + l[:180])

    txt = visible_text(html)
    print(f"\n-- COPY VISIVEL NO HTML CRU ({len(txt):,} caracteres, primeiros 3500) --")
    print(txt[:3500] if txt else "(vazio: a página monta o texto por JavaScript; um robô que não executa JS não lê nada aqui)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for p in sys.argv[1:]:
        report(p)
        print("\n")
