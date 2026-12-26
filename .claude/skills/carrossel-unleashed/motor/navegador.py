# BLACK UNLEASHED · carrossel-unleashed · código original
"""Chrome sem tela controlado pelo canal de depuração (--remote-debugging-pipe), só com Python padrão.

Abre UM Chrome para o carrossel inteiro, carrega cada slide, ESPERA o slide dizer que terminou
(body[data-status]) e então tira o PNG. Sem relógio virtual: espera de verdade a fonte e a foto.
"""
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time


class Navegador:
    def __init__(self, chrome, largura=1080, altura=1350):
        self.w, self.h = largura, altura
        self.dir = tempfile.mkdtemp(prefix="carrossel-chrome-")
        r_filho, w_pai = os.pipe()   # nós escrevemos -> Chrome lê no fd 3
        r_pai, w_filho = os.pipe()   # Chrome escreve no fd 4 -> nós lemos

        def prepara():
            # copia primeiro para números altos: se o pipe já nasceu no 3 ou 4, o dup2 direto não tiraria o CLOEXEC
            a, b = os.dup(r_filho), os.dup(w_filho)
            os.dup2(a, 3)
            os.dup2(b, 4)

        self.proc = subprocess.Popen(
            [chrome, "--headless=new", "--remote-debugging-pipe", "--disable-gpu", "--hide-scrollbars",
             "--no-first-run", "--no-default-browser-check", "--allow-file-access-from-files",
             "--force-device-scale-factor=1", "--disable-background-timer-throttling",
             "--disable-renderer-backgrounding", f"--user-data-dir={self.dir}", "about:blank"],
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            preexec_fn=prepara, close_fds=False)
        os.close(r_filho)
        os.close(w_filho)
        self.saida = os.fdopen(w_pai, "wb", buffering=0)
        self.entrada = os.fdopen(r_pai, "rb", buffering=0)
        self.buf = b""
        self.prox_id = 0

    # ---- protocolo: JSON terminado em \0
    def _le_msg(self):
        while b"\0" not in self.buf:
            pedaco = self.entrada.read(1 << 20)
            if not pedaco:
                raise RuntimeError("o Chrome fechou o canal")
            self.buf += pedaco
        msg, self.buf = self.buf.split(b"\0", 1)
        return json.loads(msg)

    def manda(self, metodo, params=None, sessao=None):
        self.prox_id += 1
        m = {"id": self.prox_id, "method": metodo, "params": params or {}}
        if sessao:
            m["sessionId"] = sessao
        self.saida.write(json.dumps(m).encode() + b"\0")
        while True:
            r = self._le_msg()
            if r.get("id") == self.prox_id:
                if "error" in r:
                    raise RuntimeError(f"{metodo}: {r['error'].get('message')}")
                return r.get("result", {})

    def avalia(self, sessao, expr):
        r = self.manda("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True}, sessao)
        return r.get("result", {}).get("value")

    # ---- uma aba por página
    def abre(self, url, largura=None, altura=None, espera_status=True, limite=30):
        alvo = self.manda("Target.createTarget", {"url": "about:blank"})["targetId"]
        s = self.manda("Target.attachToTarget", {"targetId": alvo, "flatten": True})["sessionId"]
        self.manda("Emulation.setDeviceMetricsOverride", {"width": largura or self.w, "height": altura or self.h,
                                                          "deviceScaleFactor": 1, "mobile": False}, s)
        self.manda("Page.enable", {}, s)
        self.manda("Page.navigate", {"url": url}, s)
        fim = time.time() + limite
        expr = "document.body && document.body.dataset.status || ''" if espera_status else "document.readyState"
        quer = None if espera_status else "complete"
        while time.time() < fim:
            v = self.avalia(s, expr)
            if (quer and v == quer) or (not quer and v):
                break
            time.sleep(0.05)
        if not espera_status:
            self.avalia(s, "document.fonts.ready.then(()=>1)")
            self.avalia(s, "Promise.all([...document.images].map(i=>i.decode?i.decode().catch(()=>0):0)).then(()=>1)")
        return alvo, s

    def fecha(self, alvo):
        try:
            self.manda("Target.closeTarget", {"targetId": alvo})
        except RuntimeError:
            pass

    def estado(self, s):
        return self.avalia(s, "({status: document.body.dataset.status||'sem-resposta', problemas: JSON.parse(document.body.dataset.problemas||'[]'), escala: document.body.dataset.escala||'', etapa: document.body.dataset.etapa||''})")

    def png(self, s, destino, largura=None, altura=None):
        r = self.manda("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": False,
                                                  "clip": {"x": 0, "y": 0, "width": largura or self.w,
                                                           "height": altura or self.h, "scale": 1}}, s)
        with open(destino, "wb") as f:
            f.write(base64.b64decode(r["data"]))

    def pdf(self, s, destino, largura_px, altura_px):
        r = self.manda("Page.printToPDF", {"printBackground": True, "paperWidth": largura_px / 96,
                                           "paperHeight": altura_px / 96, "marginTop": 0, "marginBottom": 0,
                                           "marginLeft": 0, "marginRight": 0, "preferCSSPageSize": True}, s)
        with open(destino, "wb") as f:
            f.write(base64.b64decode(r["data"]))

    def encerra(self):
        try:
            self.manda("Browser.close")
        except Exception:
            pass
        try:
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()
        shutil.rmtree(self.dir, ignore_errors=True)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.encerra()


def pode_usar_pipe():
    return os.name == "posix" and sys.platform != "win32"
