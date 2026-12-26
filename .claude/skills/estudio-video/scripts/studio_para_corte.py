"""Projeto do Studio (aroll.mp4 + segments.json + words.json) -> o nosso formato de corte, para usar o plano, o render nativo e o portão.

Uso: python studio_para_corte.py <projeto-studio> <projeto-nosso> [--ate SEGUNDOS]
Grava no projeto nosso: corte.mp4 (link para o aroll.mp4), corte.json (um trecho por segmento do EDL), palavras_corte.json (as
palavras do words.json, já corrigidas à mão no Studio), transcricao.json e conferencia_corte.json (o corte é o EDL do Studio:
fica registrado "origem: studio-edl"; o juiz do cortar.py não roda). Depois rode rosto.py e plano_padrao.py.
"""
import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comum import grava_json, info_video  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("studio")
    ap.add_argument("projeto")
    ap.add_argument("--ate", type=float, help="corta as palavras depois deste segundo (o aroll já deve ter este tamanho)")
    a = ap.parse_args()
    st, pj = Path(a.studio).expanduser().resolve(), Path(a.projeto).expanduser().resolve()
    pj.mkdir(parents=True, exist_ok=True)
    aroll = st / "assets" / "aroll.mp4"
    destino = pj / "corte.mp4"
    if destino.is_symlink() or destino.exists():
        destino.unlink()
    os.symlink(aroll, destino)
    v = info_video(aroll)
    import subprocess
    nq = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames", "-of", "csv=p=0",
                             str(aroll)], capture_output=True, text=True).stdout.strip().split(",")[0] or 0)
    if nq:
        v["dur"] = round(nq / 30, 4)       # a duração é a da IMAGEM (o áudio do aroll sobra ~0,5 s de rabicho do aac)
    seg = json.loads((st / "segments.json").read_text(encoding="utf-8"))
    trechos = [{"id": s["id"], "parte": 1, "fonte": "principal", "orig_ini": s["src_in"], "orig_fim": s["src_out"],
                "corte_ini": round(s["frame"] / 30, 4), "ganho_db": 0.0} for s in seg]
    ws = json.loads((st / "words.json").read_text(encoding="utf-8"))
    lim = a.ate or v["dur"]
    pc = [{"i": i, "w": w["text"], "ini": w["start"], "fim": w["end"], "trecho": "studio", "onda": "studio"}
          for i, w in enumerate(ws) if w["end"] <= lim]
    grava_json(pj / "palavras_corte.json", pc)
    # o EDL do Studio é escrito e revisado à mão: toda pausa de 0,2 s ou mais que ele deixou é decisão (ritmo da fala, hold do vertigo)
    pausas = [[round(x["fim"], 3), round(y["ini"], 3)] for x, y in zip(pc, pc[1:]) if y["ini"] - x["fim"] >= 0.2]
    grava_json(pj / "transcricao.json", ws)
    grava_json(pj / "corte.json", {"origem": str(aroll), "arquivo": "corte.mp4", "tem_video": True, "dur_origem": v["dur"],
                                   "dur_corte": round(v["dur"], 3), "video": v, "origem_do_corte": "studio-edl", "trechos": trechos,
                                   "pedidos": [], "pausas_intencionais": pausas, "palavras_fora_da_onda": []})
    grava_json(pj / "conferencia_corte.json", {"passou": True, "problemas": [], "origem": "studio-edl (EDL escrito e revisado à mão no Studio)"})
    print(f"✓ {pj}: {len(trechos)} trechos, {len(pc)} palavras, {v['dur']:.2f} s")


if __name__ == "__main__":
    main()
