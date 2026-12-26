#!/usr/bin/env python3
"""
check_setup.py: verifica se esta máquina consegue rodar a skill e diz exatamente
o que falta. Rodar SEMPRE antes da primeira utilização em uma máquina nova.

Arquitetura de credenciais POR PAPEL (decisão 12/08/2027):
  ÁUDIO:  Groq (free, até o teto) → OpenAI whisper-1 (pago) → OpenRouter (emergência)
  VÍDEO:  Gemini → OpenRouter (frames)

Sai com 0 se existir pelo menos uma ROTA DE ÁUDIO; 1 caso contrário.
"""
import os
import shutil
import subprocess
import sys

OK, NOK, AVISO = "✅", "❌", "⚠️ "


def versao(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return (out.stdout or out.stderr).splitlines()[0][:60]
    except Exception:
        return "?"


def main():
    for s in (sys.stdout, sys.stderr):  # Windows: a saída capturada usa cp1252 e o ✅ derrubava o script (10.13.0)
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    print("\n═══ video-to-text · verificação de ambiente ═══\n")
    faltas_bin = []

    print("BINÁRIOS")
    bins = [
        ("curl", True, "macOS/Linux: já vem. Windows 10+: já vem."),
        ("ffmpeg", True, "brew install ffmpeg · apt install ffmpeg · winget install Gyan.FFmpeg"),
        ("ffprobe", True, "vem com o ffmpeg"),
        ("yt-dlp", False, "brew install yt-dlp · pipx install yt-dlp: só para URLs"),
    ]
    for nome, obrigatorio, dica in bins:
        if shutil.which(nome):
            print(f"  {OK} {nome:<9} {versao([nome, '--version'])}")
        elif obrigatorio:
            print(f"  {NOK} {nome:<9} EM FALTA → {dica}")
            faltas_bin.append(nome)
        else:
            print(f"  {AVISO}{nome:<9} ausente → {dica}")

    print("\nCHAVES: cada uma tem um PAPEL; nenhuma é individualmente obrigatória")
    groq = bool(os.environ.get("GROQ_API_KEY"))
    openai = bool(os.environ.get("OPENAI_API_KEY"))
    gemini = bool(os.environ.get("GEMINI_API_KEY"))
    openrouter = bool(os.environ.get("OPENROUTER_API_KEY"))
    try:
        import mlx_whisper  # noqa: F401
        local = True
    except ImportError:
        local = False

    chaves = [
        ("GROQ_API_KEY", groq, "🎙️ áudio 1º elo (free generoso) · https://console.groq.com/keys"),
        ("OPENAI_API_KEY", openai, "🎙️ áudio 2º elo (PAGO, p/ volume: o Groq não tem upgrade) · https://platform.openai.com/api-keys"),
        ("GEMINI_API_KEY", gemini, "🖼️ vídeo 1º elo (vídeo inteiro) · https://aistudio.google.com/apikey"),
        ("OPENROUTER_API_KEY", openrouter, "🛟 emergência das duas camadas · https://openrouter.ai/keys"),
    ]
    for var, tem, dica in chaves:
        v = os.environ.get(var, "")
        if tem:
            print(f"  {OK} {var:<19} definida ({v[:6]}…{v[-4:]}, {len(v)} chars)")
        else:
            print(f"  {AVISO}{var:<19} ausente → {dica}")

    # ── rotas resultantes ────────────────────────────────────────────────────
    elos_audio = [n for n, t in [("Groq", groq), ("OpenAI whisper-1", openai),
                                 ("OpenRouter (emergência)", openrouter)] if t]
    if not elos_audio and local:
        elos_audio = ["mlx-whisper local (use --local)"]
    elos_video = [n for n, t in [("Gemini", gemini), ("OpenRouter (frames)", openrouter)] if t]

    print("\nROTAS RESULTANTES")
    print(f"  🎙️  áudio  → {' → '.join(elos_audio) if elos_audio else NOK + ' NENHUMA, a skill não roda'}")
    print(f"  🖼️  vídeo  → {' → '.join(elos_video) if elos_video else AVISO + 'nenhuma, documentos sairão SEM a seção da tela (com aviso)'}")

    print()
    if faltas_bin:
        print(f"{NOK} FALTA O ESSENCIAL: {', '.join(faltas_bin)}\n")
        return 1
    if not elos_audio:
        print(f"{NOK} NENHUMA ROTA DE ÁUDIO. Configure pelo menos uma chave de áudio")
        print("   (GROQ_API_KEY grátis, OPENAI_API_KEY paga, ou OPENROUTER_API_KEY).")
        print("   Passo a passo: CONFIGURACAO.md\n")
        return 1

    if groq and openai and gemini and openrouter:
        print(f"{OK} MODO IDEAL: as 4 chaves, cada uma no seu papel:")
        print("   free até o teto → pago assume sem perder timestamps → emergência cobre o resto.")
    elif elos_audio and elos_video:
        print(f"{OK} MODO COMPLETO: as duas camadas funcionam.")
        if groq and not openai:
            if openrouter:
                print(f"   {AVISO}Sem OPENAI_API_KEY: quando o free do Groq esgotar (429), a")
                print("      emergência OpenRouter segura o lote: mas pode perder timestamps.")
            else:
                print(f"   {AVISO}Sem OPENAI_API_KEY nem OpenRouter: quando o free do Groq")
                print("      esgotar (429), o lote PARA. Para volume, configure a OpenAI.")
        if not groq and openai:
            print("   ℹ️  Sem Groq: todo áudio é pago (whisper-1, $0.006/min). Funciona bem ,")
            print("      criar a chave free do Groq economiza esse custo no dia a dia.")
        if not groq and not openai:
            print(f"   {AVISO}Áudio só pela emergência (OpenRouter): timestamps não garantidos")
            print("      e um saldo < $0.50 PARA tudo. Configure Groq (grátis) ou OpenAI.")
        if not gemini and openrouter:
            print(f"   {AVISO}Vídeo por amostra de frames: com GEMINI_API_KEY (grátis) o vídeo")
            print("      inteiro é analisado.")
    else:
        print(f"{AVISO}MODO DEGRADADO: só áudio. Fórmulas, código e slides que existam")
        print("   na tela NÃO entrarão no documento (ele avisa isso em cada saída).")

    if local:
        print(f"\n  {OK} bônus: mlx-whisper disponível: transcrição offline com --local")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
