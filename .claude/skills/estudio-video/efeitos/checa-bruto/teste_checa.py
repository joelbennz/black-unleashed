# BLACK UNLEASHED · biblioteca de efeitos · código original
"""Teste do checa-bruto contra o gabarito humano (ESPEC, seção T: acertar pelo menos 9 de 10).

Uso: $PY teste_checa.py [--pasta efeitos/_teste/checa-bruto] [--sem-recorte] [--so c01 c02]
Lê <pasta>/gabarito.json e os brutos em <pasta>/brutos/<caso>.mp4, mede cada um e compara campo a campo.
Grava <pasta>/resultado.json e sai com erro se acertar menos de 9 de 10.
"""
import argparse
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent.parent / "scripts"))
import caminhos  # noqa: E402  (efeitos/_teste no acervo)
import checa_bruto as cb  # noqa: E402

CAMPOS = ("enquadramento", "camera", "parede_livre", "texto_sob_queixo")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pasta", default=str(caminhos.ensaio() / "checa-bruto"))
    ap.add_argument("--sem-recorte", action="store_true")
    ap.add_argument("--so", nargs="*")
    a = ap.parse_args()
    pasta = Path(a.pasta)
    gab = json.loads((pasta / "gabarito.json").read_text(encoding="utf-8"))["casos"]
    acertos, linhas, tudo = 0, [], {}
    for caso, g in gab.items():
        if a.so and caso not in a.so:
            continue
        med, _, _ = cb.mede(pasta / "brutos" / f"{caso}.mp4", com_recorte=not a.sem_recorte)
        tudo[caso] = med
        erros = []
        if len(med["cortes"]) != g["cortes"]:
            erros.append(f"cortes {len(med['cortes'])}≠{g['cortes']}")
        if len(med["trechos"]) != len(g["trechos"]):
            erros.append(f"trechos {len(med['trechos'])}≠{len(g['trechos'])}")
        for i, (tr, gt) in enumerate(zip(med["trechos"], g["trechos"])):
            achado = {"enquadramento": tr["enquadramento"], "camera": tr["camera"],
                      "parede_livre": tr["parede"]["livre"], "texto_sob_queixo": tr["texto_sob_queixo"]}
            for c in CAMPOS:
                if achado[c] != gt[c]:
                    erros.append(f"t{i + 1}.{c} {achado[c]}≠{gt[c]}")
        ok = not erros
        acertos += ok
        det = " | ".join(f"t{i + 1}: {tr['enquadramento']} (rosto {tr.get('altura_rosto')}), {tr['camera']} "
                         f"(tremor {tr['tremor']}, deriva {tr['deriva']}, zoom {tr['zoom']}, {tr['confianca']}), "
                         f"acima {tr['parede'].get('acima_px')} esq {tr['parede'].get('esq_px')} dir {tr['parede'].get('dir_px')}, "
                         f"queixo {tr['espaco_sob_queixo']}, recorte {tr['recorte']} {tr.get('tremor_borda', '')}"
                         for i, tr in enumerate(med["trechos"]))
        linhas.append(f"{'✓' if ok else '✗'} {caso}: cortes {med['cortes']} · {det}" + ("" if ok else f"\n     erros: {', '.join(erros)}"))
        print(linhas[-1], flush=True)
    n = len(linhas)
    print(f"\nACERTOS: {acertos} de {n}")
    (pasta / "resultado.json").write_text(json.dumps({"acertos": acertos, "casos": n, "linhas": linhas, "medidas": tudo},
                                                     ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(0 if n and acertos >= max(1, round(0.9 * n)) else 1)


if __name__ == "__main__":
    main()
