"""Rostos num quadro: pequenos, de lado e com pouca luz (grade de reunião, podcast, palco).

Detector principal: YuNet (modelos/face_detection_yunet_2023mar.onnx, Shiqi Yu, MIT, recibo ao lado do arquivo e
licença em licencas/LICENSE-yunet.txt), que já vem suportado no OpenCV 4.x. Reserva, se o modelo faltar: Haar
cascades do OpenCV (BSD), de frente e de perfil nos dois lados. No teste com reuniões reais o YuNet achou todos os
rostos da grade; o Haar perdeu cerca de metade.
"""
from pathlib import Path

import cv2
import numpy as np

MODELO = Path(__file__).resolve().parent / "modelos" / "face_detection_yunet_2023mar.onnx"
_yunet = {}


def _abre(tamanho, confianca):
    """No Windows o OpenCV não abre arquivo em pasta com acento (C:/Users/José/...): aí o modelo vai pela memória."""
    resto = (tamanho, confianca, 0.3, 5000)
    if str(MODELO).isascii():
        return cv2.FaceDetectorYN.create(str(MODELO), "", *resto)
    return cv2.FaceDetectorYN.create("onnx", np.frombuffer(MODELO.read_bytes(), np.uint8), np.empty(0, np.uint8), *resto)


def _haar(cinza, lado):
    frente = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    perfil = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
    eq = cv2.equalizeHist(cinza)
    w0 = cinza.shape[1]
    achados = [list(map(int, c)) for c in frente.detectMultiScale(eq, 1.1, 6, minSize=(lado, lado))]
    for espelho in (False, True):
        img = cv2.flip(eq, 1) if espelho else eq
        for x, y, w, h in perfil.detectMultiScale(img, 1.1, 5, minSize=(lado, lado)):
            achados.append([int(w0 - x - w if espelho else x), int(y), int(w), int(h)])
    return _junta(achados)


def _junta(caixas, limite=0.3):
    """Tira caixas repetidas da mesma pessoa: fica a maior."""
    fica = []
    for c in sorted(caixas, key=lambda c: -c[2] * c[3]):
        x, y, w, h = c
        if not any(max(0, min(x + w, f[0] + f[2]) - max(x, f[0])) * max(0, min(y + h, f[1] + f[3]) - max(y, f[1]))
                   > limite * min(w * h, f[2] * f[3]) for f in fica):
            fica.append(c)
    return fica


def detecta(img, minimo=0.02, confianca=0.6):
    """Caixas [x, y, w, h] num quadro (BGR ou cinza). minimo = lado mínimo do rosto, em fração da largura."""
    h0, w0 = img.shape[:2]
    lado = max(10, int(w0 * minimo))
    if MODELO.exists() and hasattr(cv2, "FaceDetectorYN"):
        bgr = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR) if img.ndim == 2 else img
        d = _yunet.get((w0, h0))
        if d is None:
            d = _yunet[(w0, h0)] = _abre((w0, h0), confianca)
        _, f = d.detect(bgr)
        if f is None:
            return []
        return [[int(r[0]), int(r[1]), int(r[2]), int(r[3])] for r in f if min(r[2], r[3]) >= lado]
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    return _haar(cinza, max(20, lado))


def mediana(caixas):
    return [float(v) for v in np.median(np.array(caixas, dtype=float), axis=0)]


def detecta_com_marcos(img, confianca=0.7):
    """Só YuNet: [{"caixa": [x, y, w, h], "olhos": [[x, y], [x, y]], "boca": [[x, y], [x, y]], "conf"}] num quadro BGR.
    Sem o modelo devolve [] (quem chama decide o que fazer)."""
    if not (MODELO.exists() and hasattr(cv2, "FaceDetectorYN")):
        return []
    h0, w0 = img.shape[:2]
    d = _yunet.get((w0, h0, confianca))
    if d is None:
        d = _yunet[(w0, h0, confianca)] = _abre((w0, h0), confianca)
    _, f = d.detect(img)
    if f is None:
        return []
    return [{"caixa": [float(v) for v in r[0:4]], "olhos": [[float(r[4]), float(r[5])], [float(r[6]), float(r[7])]],
             "boca": [[float(r[10]), float(r[11])], [float(r[12]), float(r[13])]], "conf": float(r[14])} for r in f]
