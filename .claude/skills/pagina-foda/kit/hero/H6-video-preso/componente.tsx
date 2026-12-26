"use client";
import * as React from "react";
import { AnimatePresence, motion, useMotionValueEvent, useReducedMotion, useScroll } from "motion/react";

export type VideoPresoProps = {
  video: string;
  poster: string;
  /** em: ponto da rolagem de 0 a 1 em que o texto aparece; fica até o próximo momento */
  momentos: { em: number; texto: string }[];
  /** distância presa, em alturas de tela (padrão 3) */
  distancia?: number;
  className?: string;
};

/** H6 · vídeo preso. O vídeo ocupa a tela e fica preso por uma distância de rolagem; textos curtos aparecem sobre ele em momentos marcados; depois solta. */
export function VideoPreso({ video, poster, momentos, distancia = 3, className = "" }: VideoPresoProps) {
  const reduzir = useReducedMotion();
  const ref = React.useRef<HTMLElement>(null);
  const vid = React.useRef<HTMLVideoElement>(null);
  const [ativo, setAtivo] = React.useState(-1);
  const ordenados = React.useMemo(() => [...momentos].sort((a, b) => a.em - b.em), [momentos]);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end end"] });

  useMotionValueEvent(scrollYProgress, "change", (v) => {
    let k = -1;
    ordenados.forEach((m, i) => {
      if (v >= m.em) k = i;
    });
    setAtivo(v >= 1 ? -1 : k);
    const el = vid.current;
    if (el) {
      if (v > 0 && v < 1) el.play().catch(() => {});
      else el.pause();
    }
  });

  if (reduzir) {
    return (
      <section className={`bg-background text-foreground ${className}`}>
        <div className="relative aspect-video w-full overflow-hidden bg-muted">
          <video className="h-full w-full object-cover" src={video} poster={poster} muted playsInline preload="none" controls aria-label="Vídeo" />
        </div>
        <ul className="mx-auto max-w-3xl space-y-4 px-5 py-12 text-center text-2xl font-semibold">
          {ordenados.map((m, i) => (
            <li key={i}>{m.texto}</li>
          ))}
        </ul>
      </section>
    );
  }

  return (
    <section ref={ref} className={`relative bg-background text-foreground ${className}`} style={{ height: `${(distancia + 1) * 100}svh` }}>
      <div className="sticky top-0 h-svh overflow-hidden bg-muted">
        <video ref={vid} className="absolute inset-0 h-full w-full object-cover" src={video} poster={poster} muted loop playsInline preload="none" aria-hidden="true" />
        <div className="absolute inset-0 bg-gradient-to-t from-background/80 via-background/20 to-background/40" aria-hidden="true" />
        <div className="absolute inset-0 flex items-center justify-center px-6" aria-live="polite">
          <AnimatePresence mode="wait">
            {ativo >= 0 && (
              <motion.p
                key={ativo}
                className="max-w-3xl text-balance text-center text-[clamp(1.75rem,5vw,4rem)] font-bold leading-tight tracking-tight"
                initial={{ opacity: 0, y: 24, filter: "blur(8px)" }}
                animate={{ opacity: 1, y: 0, filter: "blur(0px)" }}
                exit={{ opacity: 0, y: -24, filter: "blur(8px)" }}
                transition={{ duration: 0.45, ease: [0.22, 1, 0.36, 1] }}
              >
                {ordenados[ativo].texto}
              </motion.p>
            )}
          </AnimatePresence>
        </div>
      </div>
    </section>
  );
}
export default VideoPreso;
