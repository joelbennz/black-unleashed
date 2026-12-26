"""Exporta a versão aprovada pela nota, sem sobrescrever nada.

Uso: python exportar.py <projeto> <pasta-de-entrega> <nome> [--video saida/video.mp4]
Só exporta se <projeto>/nota.json disser "passou". Grava <entrega>/<nome>-v001.mp4 (v002, v003... se já existir)
e, ao lado, <nome>-v001.json com a nota, o plano e a origem.
"""
import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import grava_json, le_json  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("entrega")
    ap.add_argument("nome")
    ap.add_argument("--video", default="saida/video.mp4")
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    nota = le_json(proj / "nota.json")
    video = proj / a.video
    if not nota["passou"] or Path(nota["video"]).resolve() != video.resolve():
        motivo = "; ".join(nota.get("reprovacoes", [])[:3]) or f"nota {nota['nota']}"
        sys.exit(f"✖ não exporto: o portão não passou ({motivo}) ou a nota é de outro arquivo. Rode o nota.py de novo.")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import protocolo                                     # e o portão contra a referência (igual ou acima)
    protocolo.exige_comparacao(proj)
    destino = Path(a.entrega).expanduser().resolve()
    destino.mkdir(parents=True, exist_ok=True)
    v = 1
    while (destino / f"{a.nome}-v{v:03d}.mp4").exists():
        v += 1
    final = destino / f"{a.nome}-v{v:03d}.mp4"
    shutil.copy2(video, final)
    opc = lambda f: le_json(proj / f) if (proj / f).exists() else None      # formato animado não tem plano/corte
    grava_json(final.with_suffix(".json"), {"versao": v, "nota": nota, "plano": opc("plano.json"),
                                            "corte": (opc("corte.json") or {}).get("origem"),
                                            "telas": "telas.js" if (proj / "telas.js").exists() else None})
    print(f"✓ exportado: {final}")


if __name__ == "__main__":
    main()
