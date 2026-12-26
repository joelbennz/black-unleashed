"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";

export type VideoDeFundoComMolduraProps = {
  video: string;
  poster: string;
  titulo: string;
  subtitulo?: string;
  cta: { texto: string; href: string };
  className?: string;
};

/** H4 · vídeo de fundo com moldura. Vídeo em loop, mudo, numa moldura arredondada que cresce até a borda; título e botão entram em cascata (120 ms). */
export function VideoDeFundoComMoldura({ video, poster, titulo, subtitulo, cta, className = "" }: VideoDeFundoComMolduraProps) {
  const reduzir = useReducedMotion();
  const entra = (n: number) =>
    reduzir
      ? {}
      : {
          initial: { opacity: 0, y: 24 },
          animate: { opacity: 1, y: 0 },
          transition: { duration: 0.6, delay: 0.7 + n * 0.12, ease: [0.22, 1, 0.36, 1] as const },
        };

  return (
    <section className={`bg-background text-foreground ${className}`}>
      <motion.div
        className="relative flex min-h-svh items-end overflow-hidden bg-muted"
        initial={reduzir ? false : { margin: "20px", borderRadius: "32px" }}
        animate={{ margin: "0px", borderRadius: "0px" }}
        transition={{ duration: 1.1, ease: [0.22, 1, 0.36, 1] }}
      >
        <video
          className="absolute inset-0 h-full w-full object-cover"
          src={video}
          poster={poster}
          autoPlay={!reduzir}
          muted
          loop
          playsInline
          preload="auto"
          aria-hidden="true"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-background/90 via-background/40 to-transparent" aria-hidden="true" />
        <div className="relative z-10 mx-auto w-full max-w-5xl px-5 pb-14 pt-32 sm:pb-20">
          <motion.h1
            {...entra(0)}
            className="max-w-3xl text-balance text-[clamp(2.1rem,6vw,4.75rem)] font-bold leading-[1.05] tracking-tight"
          >
            {titulo}
          </motion.h1>
          {subtitulo && (
            <motion.p {...entra(1)} className="mt-5 max-w-xl text-pretty text-base text-muted-foreground sm:text-lg">
              {subtitulo}
            </motion.p>
          )}
          <motion.div {...entra(subtitulo ? 2 : 1)} className="mt-8">
            <a
              href={cta.href}
              className="inline-flex items-center justify-center rounded-lg bg-primary px-7 py-3.5 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
            >
              {cta.texto}
            </a>
          </motion.div>
        </div>
      </motion.div>
    </section>
  );
}
export default VideoDeFundoComMoldura;
