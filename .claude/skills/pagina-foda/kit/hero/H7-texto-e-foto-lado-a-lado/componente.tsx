"use client";
import * as React from "react";
import Image from "next/image";
import { motion, useReducedMotion } from "motion/react";
import { Check } from "lucide-react";

export type TextoEFotoProps = {
  selo?: string;
  titulo: string;
  subtitulo?: string;
  cta: { texto: string; href: string };
  /** três provas curtas (ex.: números ou frases) */
  provas?: string[];
  foto: { src: string; alt: string };
  className?: string;
};

/** H7 · texto e foto lado a lado. Texto à esquerda, foto do especialista à direita em forma orgânica; no celular, a foto vem em cima. */
export function TextoEFoto({ selo, titulo, subtitulo, cta, provas = [], foto, className = "" }: TextoEFotoProps) {
  const reduzir = useReducedMotion();
  const anim = (d: number) =>
    reduzir
      ? {}
      : { initial: { opacity: 0, y: 20 }, animate: { opacity: 1, y: 0 }, transition: { duration: 0.6, delay: d, ease: [0.22, 1, 0.36, 1] as const } };

  return (
    <section className={`relative overflow-hidden bg-background text-foreground ${className}`}>
      <div className="mx-auto grid max-w-6xl items-center gap-10 px-5 py-14 sm:py-20 lg:grid-cols-[1.1fr_0.9fr] lg:gap-14">
        <motion.div
          {...(reduzir ? {} : { initial: { opacity: 0, scale: 0.94 }, animate: { opacity: 1, scale: 1 }, transition: { duration: 0.8, ease: [0.22, 1, 0.36, 1] as const } })}
          className="relative order-first mx-auto w-full max-w-sm lg:order-last lg:max-w-none"
        >
          <div
            className="absolute -inset-4 -z-10 bg-gradient-to-br from-primary/40 to-accent/30 blur-2xl"
            style={{ borderRadius: "58% 42% 55% 45% / 48% 58% 42% 52%" }}
            aria-hidden="true"
          />
          <div
            className="relative aspect-[4/5] w-full overflow-hidden bg-muted"
            style={{ borderRadius: "58% 42% 55% 45% / 48% 58% 42% 52%" }}
          >
            <Image src={foto.src} alt={foto.alt} fill sizes="(min-width: 1024px) 480px, 90vw" className="object-cover" priority />
          </div>
        </motion.div>

        <div className="text-center lg:text-left">
          {selo && (
            <motion.span
              {...anim(0.05)}
              className="inline-flex items-center rounded-full border border-border bg-muted px-4 py-1.5 text-xs font-medium tracking-wide text-muted-foreground"
            >
              {selo}
            </motion.span>
          )}
          <motion.h1 {...anim(0.12)} className="mt-5 text-balance text-[clamp(2rem,5vw,3.75rem)] font-bold leading-[1.06] tracking-tight">
            {titulo}
          </motion.h1>
          {subtitulo && (
            <motion.p {...anim(0.2)} className="mx-auto mt-5 max-w-xl text-pretty text-base text-muted-foreground sm:text-lg lg:mx-0">
              {subtitulo}
            </motion.p>
          )}
          <motion.div {...anim(0.28)} className="mt-8">
            <a
              href={cta.href}
              className="inline-flex w-full items-center justify-center rounded-lg bg-primary px-7 py-3.5 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring sm:w-auto"
            >
              {cta.texto}
            </a>
          </motion.div>
          {provas.length > 0 && (
            <motion.ul {...anim(0.36)} className="mt-8 flex flex-col items-center gap-3 text-sm text-muted-foreground sm:flex-row sm:flex-wrap sm:justify-center lg:justify-start">
              {provas.slice(0, 3).map((p, i) => (
                <li key={i} className="inline-flex items-center gap-2">
                  <Check aria-hidden className="size-4 shrink-0 text-accent" />
                  {p}
                </li>
              ))}
            </motion.ul>
          )}
        </div>
      </div>
    </section>
  );
}
export default TextoEFoto;
