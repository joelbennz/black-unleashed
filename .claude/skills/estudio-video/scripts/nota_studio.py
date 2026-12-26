"""Portão final para reel montado pelo Studio (efeitos por cima do nosso corte). Só PASSOU exporta.

Uso: python nota_studio.py <projeto-studio> <render.mp4> (--corte <nosso projeto> | --sem-corte) [--olhei]

O nota.py mede o nosso plano (plano_resolvido.json); um reel do Studio não tem esse plano. Este portão mede o
arquivo final e o que o Studio deixa no projeto (words.json, layout.json, plan.json):

Reprova (cada um sozinho barra a entrega):
  · corte reprovado pelo juiz (conferencia_corte.json do nosso projeto, em --corte). Sem o nosso corte, diga
    --sem-corte (fica registrado);
  · fala com buraco de 0,25 s ou mais entre palavras (medido nas palavras: a trilha esconde o silêncio na onda);
  · volume fora de -14 ± 1 LUFS ou pico real acima de -1 dBTP;
  · imagem e som de tamanhos diferentes (mais de 1 quadro), ou fora de 1080x1920 a 30 fps;
  · preto de 0,08 s ou mais (a abertura é perdoada);
  · quadro fora dos efeitos em que a legenda ou um texto entra no rosto ou na área vermelha (frames_check.py do
    Studio compara com o corte cru);
  · quadros dentro dos efeitos sem conferência: o efeito mexe na imagem de propósito, então eles só passam
    olhando a folha work/check/<render>.jpg e rodando de novo com --olhei;
  · export em HDR ou com cores fora de BT.709 (iPhone grava HLG/BT.2020; precisa converter na ingestão: scripts/hdr.py);
  · camada ou efeito do plan.json (layers, slots) que NÃO aparece no quadro (compara o quadro do render com o aroll.mp4
    limpo na janela da camada) e render mais velho que o index.html / plan.json (render reaproveitado de antes da camada);
  · corte de vídeo longo (Formato 3, corte_origem.json no nosso projeto): duração fora de 15–90 s ou fala depois
    de 0,6 s.
Grava <projeto-studio>/nota-studio.json. Sai com código 1 se reprovar.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import hdr  # noqa: E402
from comum import grava_json, le_json, roda  # noqa: E402

import numpy as np  # noqa: E402

LIMIAR_CAMADA = 0.28      # sem camada o render difere do aroll ~0,18 (só cor/legenda); com camada ou efeito passa de ~0,35
STUDIO = Path(__file__).resolve().parent.parent / 'studio'


def python_do_studio():
    if os.environ.get('STUDIO_PY'):
        return os.environ['STUDIO_PY']
    for base in ('~/Library/Application Support/video-studio', '~/AppData/Roaming/video-studio',
                 '~/.local/share/video-studio', '~/.video-studio'):
        p = Path(os.path.expanduser(base)) / '.platform.json'
        if p.exists():
            try:
                py = json.loads(p.read_text(encoding='utf-8')).get('python')
            except ValueError:
                py = None
            if py and Path(py).exists():
                return py
    sys.exit('✖ não achei o Python do Studio (.platform.json). Rode o setup: bash studio/scripts/start.sh')


def mede_volume(video):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(video), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rfind('Summary:'):]
    return (float(re.search(r'I:\s+(-?[\d.]+) LUFS', txt).group(1)),
            float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', txt).group(1)))


def quadro_cinza(video, t, w=216, h=384):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0.0, t):.3f}', '-i', str(video), '-frames:v', '1', '-vf',
                        f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    if len(r.stdout) < w * h:
        return None
    return np.frombuffer(r.stdout[: w * h], np.uint8).reshape(h, w).astype(np.float32)


def camadas_no_quadro(proj, video, plan):
    """Cada camada (layers) e efeito (slots) do plano tem que mudar o quadro dentro da janela dele. Compara o render com o
    aroll.mp4 limpo no mesmo instante (o render é feito em cima dele). Devolve (as que faltam, quantas viu, sem_base)."""
    aroll = proj / 'assets' / 'aroll.mp4'
    if not aroll.exists():
        return [], 0, True
    itens = [(f"camada '{l.get('id', '?')}'", float(l['from']), float(l['to'])) for l in plan.get('layers') or []]
    itens += [(f"efeito '{s.get('slot', s.get('key', '?'))}'", float(s['from']), float(s['to'])) for s in plan.get('slots') or [] if not s.get('off')]
    faltam, vistas = [], 0
    for nome, t0, t1 in itens:
        momentos = [t0 + min(0.9, (t1 - t0) * 0.6), (t0 + t1) / 2]
        melhor = 0.0
        for t in momentos:
            a, b = quadro_cinza(aroll, t), quadro_cinza(video, t)
            if a is not None and b is not None:
                z = lambda x: (x - x.mean()) / (x.std() + 1e-6)          # tira a diferença de brilho/contraste (cor do render)
                melhor = max(melhor, float(np.abs(z(a[:215]) - z(b[:215])).mean()), float(np.abs(z(a) - z(b)).mean()))
        if melhor < LIMIAR_CAMADA:
            faltam.append(f'{nome} de {t0:.1f} a {t1:.1f} s (diferença para o aroll limpo {melhor:.2f} < {LIMIAR_CAMADA})')
        else:
            vistas += 1
    return faltam, vistas, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('projeto', help='pasta do projeto do Studio (tem words.json e layout.json)')
    ap.add_argument('render', help='o mp4 final (ou renders/<nome>.mp4)')
    ap.add_argument('--corte', help='nosso projeto do corte (conferencia_corte.json)')
    ap.add_argument('--sem-corte', action='store_true', help='o reel não passou pelo nosso corte (fica registrado)')
    ap.add_argument('--olhei', action='store_true', help='conferi olhando a folha: nada sobre olhos e boca, texto na área segura')
    a = ap.parse_args()
    proj = Path(a.projeto).resolve()
    video = Path(a.render)
    if not video.is_absolute() and not video.exists():
        video = proj / a.render
    if not video.exists():
        sys.exit(f'✖ não achei {video}')
    if not a.corte and not a.sem_corte:
        sys.exit('✖ diga de onde veio o corte: --corte <nosso projeto> (o juiz precisa ter PASSADO) ou --sem-corte')

    itens, reprova = {}, []

    def item(nome, ok, detalhe):
        itens[nome] = {'ok': bool(ok), 'detalhe': detalhe}
        if not ok:
            reprova.append(f'{nome}: {detalhe}')

    # corte
    corte = Path(a.corte).resolve() if a.corte else None
    if corte:
        cc = corte / 'conferencia_corte.json'
        if not cc.exists():
            item('corte', False, f'não checado: sem {cc}')
        else:
            c = le_json(cc)
            item('corte', c['passou'], 'juiz aprovou' if c['passou'] else '; '.join(c['problemas']))
    else:
        itens['corte'] = {'ok': True, 'detalhe': 'sem o nosso corte (--sem-corte)'}

    # fala: buracos entre palavras
    ws = le_json(proj / 'words.json') if (proj / 'words.json').exists() else []
    if not ws:
        item('fala', False, 'não checado: sem words.json no projeto do Studio')
    else:
        intenc = []
        if corte and (corte / 'corte.json').exists():           # pausa que o corte registrou como intencional (EDL feito à mão) não conta
            intenc = [(a0, a1) for a0, a1 in le_json(corte / 'corte.json').get('pausas_intencionais', []) if a0 is not None and a1 is not None]
        buracos = [round(x['end'], 2) for x, y in zip(ws, ws[1:]) if y['start'] - x['end'] >= 0.25
                   and not any(a0 - 0.1 <= x['end'] <= a1 + 0.1 for a0, a1 in intenc)]
        item('fala', not buracos, f'{len(buracos)} buraco(s) de 0,25 s ou mais' + (f' em {buracos[:6]}' if buracos else ''))

    # volume
    lufs, pico = mede_volume(video)
    item('volume', abs(lufs + 14) <= 1 and pico <= -1.0, f'{lufs} LUFS (alvo -14 ± 1), pico {pico} dBFS (máximo -1)')

    # duração e formato
    r = roda(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration,width,height,r_frame_rate,nb_frames',
              '-of', 'json', str(video)])
    st = json.loads(r.stdout)['streams']
    v = next(s for s in st if s['codec_type'] == 'video')
    au = next((s for s in st if s['codec_type'] == 'audio'), None)
    dv, da = float(v['duration']), float(au['duration']) if au else 0.0
    quadros = int(v.get('nb_frames') or 0)
    fmt_ok = (int(v['width']), int(v['height'])) == (1080, 1920) and v['r_frame_rate'] in ('30/1', '30000/1000')
    item('duracao', au is not None and abs(dv - da) <= 1 / 30 and abs(quadros / 30 - da) <= 1 / 30 and fmt_ok,
         f'imagem {dv:.3f} s ({quadros} quadros), som {da:.3f} s, {v["width"]}x{v["height"]} @ {v["r_frame_rate"]}')

    # preto
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(video), '-vf', 'blackdetect=d=0.08:pix_th=0.06', '-an', '-f', 'null', '-'],
                       capture_output=True, text=True)
    pretos = [x for x in re.findall(r'black_start:([\d.]+)', r.stderr) if float(x) > 0.05]
    item('preto', not pretos, f'{len(pretos)} trecho(s) preto(s)' + (f' em {pretos[:5]}' if pretos else ''))

    # cor: SDR BT.709 (o iPhone grava HLG/BT.2020 e, sem conversão, o vídeo sai lavado/estourado)
    mot = hdr.eh_hdr_ou_fora_do_padrao(video)
    item('cor_sdr_bt709', not mot, 'SDR BT.709' if not mot else 'export fora de SDR BT.709: ' + '; '.join(mot) +
         ' (converta na ingestão: scripts/hdr.py; o assemble.py do Studio já faz)')

    # camadas e efeitos do plano no quadro; render mais novo que o index.html e o plan.json
    plan0 = le_json(proj / 'plan.json') if (proj / 'plan.json').exists() else {}
    velhos = [n for n in ('index.html', 'plan.json') if (proj / n).exists() and (proj / n).stat().st_mtime > video.stat().st_mtime + 1]
    item('render_atual', not velhos, 'render mais novo que ' + ', '.join(['index.html', 'plan.json']) if not velhos else
         f'o render é mais velho que {", ".join(velhos)}: foi feito antes da última mudança do plano. Renderize de novo')
    faltam, vistas, sem_base = camadas_no_quadro(proj, video, plan0)
    if sem_base:
        item('camadas_no_quadro', False, 'não checado: sem assets/aroll.mp4 para comparar')
    else:
        item('camadas_no_quadro', not faltam, f'{vistas} camada(s)/efeito(s) do plano vistos no quadro' if not faltam else
             'NÃO aparecem no quadro: ' + '; '.join(faltam) + ' (render velho ou camada perdida: renderize de novo)')

    # rosto e área segura: frames_check do Studio, nos meios dos efeitos e espalhado pela fala
    plan = le_json(proj / 'plan.json') if (proj / 'plan.json').exists() else {}
    slots = [s for s in (plan.get('slots') or []) if not s.get('off')]
    meios = [round((float(s['from']) + float(s['to'])) / 2, 2) for s in slots]
    espalhados = [round((w['start'] + w['end']) / 2, 2) for w in ws[:: max(1, len(ws) // 12)]] if ws else [1.0]
    momentos = sorted(set(meios + espalhados))
    r = subprocess.run([python_do_studio(), str(STUDIO / 'scripts' / 'frames_check.py'), str(proj), str(video),
                        '--at', ','.join(f'{t:.2f}' for t in momentos), '--punched'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    folha = re.search(r'-> (.+\.jpg)', r.stdout)
    if r.returncode != 0 or not folha:
        item('rosto_zona', False, 'não checado: frames_check falhou: ' + (r.stderr or r.stdout)[-300:])
    else:
        marcados = re.findall(r'^\s*([\d.]+)s .*<< LOOK AT THIS FRAME', r.stdout, re.M)
        if 'numbers are skipped' in r.stdout or 'no face box is drawn' in r.stdout:
            # o estilo da legenda mexe na imagem inteira: o Studio não mede nada sozinho, então vale o olho
            item('rosto_zona', a.olhei, ('conferido olhando a folha' if a.olhei else 'o estilo mexe na imagem inteira e o Studio '
                 'não mede sozinho: abra a folha e rode de novo com --olhei') + f' · folha {folha.group(1)}')
            marcados = None
        if marcados is not None:
          item('rosto_zona', not marcados, f'{len(marcados)} quadro(s) fora dos efeitos com algo no rosto ou na área vermelha'
               + (f' em {marcados[:6]} s' if marcados else '') + f' · folha {folha.group(1)}')
        if slots:
            item('efeitos_olhados', a.olhei, (f'{len(slots)} efeito(s) conferidos olhando a folha' if a.olhei else
                 f'{len(slots)} efeito(s) mexem na imagem e só passam olhando: abra {folha.group(1)} '
                 '(nada sobre olhos e boca, texto fora do vermelho, borda do recorte limpa) e rode de novo com --olhei'))

    # Formato 3: corte de vídeo longo
    if corte and (corte / 'corte_origem.json').exists():
        item('duracao_reels', 15 <= dv <= 90, f'{dv:.1f} s (de 15 a 90 s)')
        if ws:
            item('comeco', ws[0]['start'] <= 0.6, f'primeira palavra em {ws[0]["start"]:.2f} s (até 0,6 s)')

    passou = not reprova
    grava_json(proj / 'nota-studio.json', {'passou': passou, 'reprovacoes': reprova, 'itens': itens, 'video': str(video),
                                           'olhei': a.olhei, 'corte': str(corte) if corte else None})
    print(f"{'✓ PASSOU' if passou else f'✖ REPROVOU ({len(reprova)})'} · portão do Studio")
    for k, x in itens.items():
        print(f"  {'✓' if x['ok'] else '✖'} {k:<16} {x['detalhe']}")
    sys.exit(0 if passou else 1)


if __name__ == '__main__':
    main()
