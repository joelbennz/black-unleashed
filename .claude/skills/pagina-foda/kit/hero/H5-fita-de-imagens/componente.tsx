"use client";
import * as React from "react";
import Image from "next/image";

export type FitaDeImagensProps = {
  imagens: { src: string; alt?: string }[];
  titulo: string;
  subtitulo?: string;
  cta: { texto: string; href: string };
  /** quantidade de fileiras, 2 ou 3 (padrão 3) */
  fileiras?: 2 | 3;
  /** segundos para uma volta (padrão 60) */
  duracao?: number;
  className?: string;
};

/** H5 · fita de imagens. Fileiras de fotos correndo devagar em sentidos opostos atrás do título. Pausa no hover, no foco ou ao tocar. */
export function FitaDeImagens({ imagens, titulo, subtitulo, cta, fileiras = 3, duracao = 60, className = "" }: FitaDeImagensProps) {
  const [pausado, setPausado] = React.useState(false);
  const grupos = React.useMemo(() => {
    const out: { src: string; alt?: string }[][] = Array.from({ length: fileiras }, () => []);
    imagens.forEach((im, i) => out[i % fileiras].push(im));
    // garante conteúdo suficiente em cada fileira
    return out.map((g) => {
      const base = g.length ? g : imagens;
      let r = [...base];
      while (r.length < 6 && base.length) r = [...r, ...base];
      return r;
    });
  }, [imagens, fileiras]);

  return (
    <section
      className={`relative isolate overflow-hidden bg-background text-foreground ${className}`}
      onPointerEnter={(e) => e.pointerType === "mouse" && setPausado(true)}
      onPointerLeave={(e) => e.pointerType === "mouse" && setPausado(false)}
      onFocus={() => setPausado(true)}
      onBlur={() => setPausado(false)}
      onPointerUp={(e) => e.pointerType !== "mouse" && setPausado((v) => !v)}
      data-pausado={pausado}
    >
      <style>{`
        @keyframes kit-fita-esq { from { transform: translateX(0) } to { transform: translateX(-50%) } }
        @keyframes kit-fita-dir { from { transform: translateX(-50%) } to { transform: translateX(0) } }
        .kit-fita-trilha { animation-timing-function: linear; animation-iteration-count: infinite; }
        [data-pausado="true"] .kit-fita-trilha { animation-play-state: paused; }
        @media (prefers-reduced-motion: reduce) { .kit-fita-trilha { animation: none !important; } }
      `}</style>
      <div className="absolute inset-0 -z-10 flex flex-col justify-center gap-4 py-4 opacity-60" aria-hidden="true">
        {grupos.map((g, f) => (
          <div key={f} className="overflow-hidden">
            <div
              className="kit-fita-trilha flex w-max gap-4"
              style={{ animationName: f % 2 ? "kit-fita-dir" : "kit-fita-esq", animationDuration: `${duracao + f * 8}s` }}
            >
              {[...g, ...g].map((im, i) => (
                <div key={i} className="relative h-32 w-48 shrink-0 overflow-hidden rounded-lg bg-muted sm:h-40 sm:w-60">
                  <Image src={im.src} alt="" fill sizes="240px" className="object-cover" />
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
      <div className="absolute inset-0 -z-10 bg-gradient-to-b from-background/70 via-background/85 to-background/70" aria-hidden="true" />
      <div className="mx-auto flex min-h-[34rem] max-w-4xl flex-col items-center justify-center px-5 py-24 text-center sm:min-h-[40rem]">
        <h1 className="text-balance text-[clamp(2.1rem,6vw,4.5rem)] font-bold leading-[1.06] tracking-tight">{titulo}</h1>
        {subtitulo && <p className="mt-5 max-w-2xl text-pretty text-base text-muted-foreground sm:text-lg">{subtitulo}</p>}
        <a
          href={cta.href}
          className="mt-8 inline-flex items-center justify-center rounded-lg bg-primary px-7 py-3.5 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
        >
          {cta.texto}
        </a>
      </div>
    </section>
  );
}
export default FitaDeImagens;
