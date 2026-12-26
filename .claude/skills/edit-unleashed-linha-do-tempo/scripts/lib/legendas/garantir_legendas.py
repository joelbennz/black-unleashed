#!/usr/bin/env python3
"""garantir_legendas.py · Edit Unleashed: deixa o montador das peças (estudio-video/efeitos/_base/montar.py) capaz de
renderizar as legendas (video:legenda:*).

Problema que resolve: o montar.py de algumas instalações não cola o motor das legendas (efeitos/legendas/_motor.js)
no HTML da legenda, e o render falha com "LEG is not defined". Este script faz, de forma idempotente (rodar de novo
não muda nada) e sem apagar nada:
  1. registra a fonte Silkscreen (OFL; pixel da legenda Fliperama) em FAMILIAS;
  2. acrescenta fontes_estilo() (fonte que o estilo da legenda pede: serifa, mono, mão, pixel);
  3. cola o motor das legendas no lugar de /*@MOTOR_LEGENDA*/ e aplica as fontes do estilo;
  4. copia as fontes Silkscreen (e a licença) para estudio-video/fontes/silkscreen se faltarem.
Antes de mexer, guarda o montar.py original em efeitos/_base/_backup/montar.py.antes-legendas (uma vez).

Uso: python3 garantir_legendas.py <pasta estudio-video> [--conferir]
  --conferir: só diz se está pronto (saída 0) ou o que falta (saída 3), sem alterar nada.
Saída 0 = pronto · 1 = não deu (a fonte do montar.py mudou ou falta o motor) · 3 = faltava (só no --conferir).
Só a biblioteca padrão do Python 3.8+. Igual no Mac e no Windows.
"""
import shutil
import sys
from pathlib import Path

for _f in (sys.stdout, sys.stderr):           # Windows: console cp1252 não imprime ✔/✖
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

AQUI = Path(__file__).resolve().parent
MARCA_MOTOR = "/*@MOTOR_LEGENDA*/"

FAMILIA_ANTES = '    "Permanent Marker": [("permanent-marker/PermanentMarker-Regular.ttf", "normal", "400")],\n'
FAMILIA_SILK = ('    "Silkscreen": [("silkscreen/Silkscreen-Regular.ttf", "normal", "400"),          # pixel da legenda Fliperama\n'
                '                   ("silkscreen/Silkscreen-Bold.ttf", "normal", "700")],\n')

FUNC_ANTES = "def font_faces(fam, arquivo, projeto):\n"
FUNC_FONTES = '''def fontes_estilo(pedidas, cena_sel, projeto):
    """{ papel: família } -> @font-face + --fe-<papel>. Só famílias OFL registradas em FAMILIAS."""
    faces, linhas = [], []
    for papel, fam in pedidas.items():
        if fam not in FAMILIAS:
            erro(f"fonte de estilo '{fam}' não está em FAMILIAS (baixe a OFL para fontes/ com a licença e registre)")
        faces += font_faces(fam, None, projeto)
        linhas.append(f'--fe-{papel}: "{fam}";')
    return "\\n".join(faces) + f"\\n{cena_sel} {{ {' '.join(linhas)} }}"


'''

LOOP_ANTES = ('    for marcador, valor in (("/*@BASE_CSS*/", base_css), ("/*@TOKENS*/", tokens_css(M, f"#{cid}-cena", projeto)),\n'
              '                            ("/*@DADOS*/", dados)):\n')
LOOP_DEPOIS = ('    tokens = tokens_css(M, f"#{cid}-cena", projeto)\n'
               '    if P.get("fontes_estilo"):                       # fonte que o estilo da legenda pede (mono, serifa, pixel)\n'
               '        tokens += "\\n" + fontes_estilo(P["fontes_estilo"], f"#{cid}-cena", projeto)\n'
               '    if "/*@MOTOR_LEGENDA*/" in html:                 # motor comum das legendas\n'
               '        html = html.replace("/*@MOTOR_LEGENDA*/", (EFEITOS / "legendas" / "_motor.js").read_text(encoding="utf-8"))\n'
               '    for marcador, valor in (("/*@BASE_CSS*/", base_css), ("/*@TOKENS*/", tokens),\n'
               '                            ("/*@DADOS*/", dados)):\n')


def ler(p):
    b = p.read_bytes()
    crlf = b"\r\n" in b
    return b.decode("utf-8").replace("\r\n", "\n"), crlf


def passos(txt):
    """[(nome, pronto?)] do que o montar.py já tem."""
    return [("fonte Silkscreen em FAMILIAS", '"Silkscreen"' in txt),
            ("fontes_estilo()", "def fontes_estilo(" in txt),
            ("motor das legendas colado no HTML", MARCA_MOTOR in txt and '"legendas" / "_motor.js"' in txt)]


def fontes_faltando(estudio):
    pasta = estudio / "fontes" / "silkscreen"
    return [n for n in ("Silkscreen-Regular.ttf", "Silkscreen-Bold.ttf") if not (pasta / n).is_file()]


def main(argv):
    conferir = "--conferir" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print("uso: garantir_legendas.py <pasta estudio-video> [--conferir]", file=sys.stderr)
        return 1
    estudio = Path(args[0]).resolve()
    montar = estudio / "efeitos" / "_base" / "montar.py"
    motor = estudio / "efeitos" / "legendas" / "_motor.js"
    if not montar.is_file() or not motor.is_file():
        print(f"✖ legendas: faltam {'montar.py' if not montar.is_file() else '_motor.js'} em {estudio / 'efeitos'} (a biblioteca de efeitos não está instalada)")
        return 1
    txt, crlf = ler(montar)
    falta = [n for n, ok in passos(txt) if not ok] + [f"fonte {n}" for n in fontes_faltando(estudio)]
    if not falta:
        print("✔ legendas: montar.py já cola o motor das legendas")
        return 0
    if conferir:
        print("legendas: falta " + "; ".join(falta))
        return 3
    novo = txt
    if '"Silkscreen"' not in novo:
        if FAMILIA_ANTES not in novo:
            print("✖ legendas: o montar.py mudou (não achei a lista FAMILIAS); peça atualização do Edit Unleashed"); return 1
        novo = novo.replace(FAMILIA_ANTES, FAMILIA_ANTES + FAMILIA_SILK, 1)
    if "def fontes_estilo(" not in novo:
        if FUNC_ANTES not in novo:
            print("✖ legendas: o montar.py mudou (não achei font_faces); peça atualização do Edit Unleashed"); return 1
        novo = novo.replace(FUNC_ANTES, FUNC_FONTES + FUNC_ANTES, 1)
    if not (MARCA_MOTOR in novo and '"legendas" / "_motor.js"' in novo):
        if LOOP_ANTES not in novo:
            print("✖ legendas: o montar.py mudou (não achei a montagem do HTML); peça atualização do Edit Unleashed"); return 1
        novo = novo.replace(LOOP_ANTES, LOOP_DEPOIS, 1)
    if novo != txt:
        bk = montar.parent / "_backup"
        bk.mkdir(exist_ok=True)
        if not (bk / "montar.py.antes-legendas").exists():
            shutil.copy2(montar, bk / "montar.py.antes-legendas")
        montar.write_bytes((novo.replace("\n", "\r\n") if crlf else novo).encode("utf-8"))
    if fontes_faltando(estudio):
        dst = estudio / "fontes" / "silkscreen"
        dst.mkdir(parents=True, exist_ok=True)
        for n in ("Silkscreen-Regular.ttf", "Silkscreen-Bold.ttf", "OFL.txt", "ORIGEM.txt"):
            if (AQUI / n).is_file() and not (dst / n).exists():
                shutil.copy2(AQUI / n, dst / n)
        lic = estudio / "efeitos" / "licencas"
        if lic.is_dir() and not (lic / "OFL-Silkscreen.txt").exists() and (AQUI / "OFL.txt").is_file():
            shutil.copy2(AQUI / "OFL.txt", lic / "OFL-Silkscreen.txt")
    print("✔ legendas: montar.py agora cola o motor das legendas (original em efeitos/_base/_backup/)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
