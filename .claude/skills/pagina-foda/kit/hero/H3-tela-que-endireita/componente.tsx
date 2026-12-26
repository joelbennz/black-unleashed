"use client";
import * as React from "react";
import Image from "next/image";
import { motion, useReducedMotion, useScroll, useTransform } from "motion/react";

export type TelaQueEndireitaProps = {
  titulo: string;
  imagem: string;
  alt?: string;
  subtitulo?: string;
  className?: string;
};

/** H3 · tela que endireita. Quadro (print ou mockup) inclinado em 3D que fica reto conforme se rola. */
export function TelaQueEndireita({ titulo, imagem, alt = "", subtitulo, className = "" }: TelaQueEndireitaProps) {
  const reduzir = useReducedMotion();
  const ref = React.useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "center center"] });
  const girar = useTransform(scrollYProgress, [0, 1], [24, 0]);
  const escala = useTransform(scrollYProgress, [0, 1], [0.9, 1]);
  const subir = useTransform(scrollYProgress, [0, 1], [30, 0]);

  return (
    <section className={`relative overflow-hidden bg-background px-5 pb-24 pt-16 text-foreground sm:pt-24 ${className}`}>
      <div className="mx-auto max-w-4xl text-center">
        <h1 className="text-balance text-[clamp(2rem,5.6vw,4.25rem)] font-bold leading-[1.08] tracking-tight">{titulo}</h1>
        {subtitulo && <p className="mx-auto mt-5 max-w-2xl text-pretty text-base text-muted-foreground sm:text-lg">{subtitulo}</p>}
      </div>
      <div ref={ref} className="mx-auto mt-12 max-w-5xl [perspective:1200px]">
        <motion.div
          className="rounded-xl border border-border bg-card p-2 shadow-2xl sm:p-3"
          style={
            reduzir
              ? undefined
              : { rotateX: girar, scale: escala, y: subir, transformOrigin: "50% 0%", boxShadow: "0 40px 90px -30px color-mix(in oklab, var(--primary) 45%, transparent)" }
          }
        >
          <div className="relative aspect-[16/10] overflow-hidden rounded-lg bg-muted">
            <Image src={imagem} alt={alt} fill sizes="(min-width: 1024px) 1024px, 100vw" className="object-cover" priority />
          </div>
        </motion.div>
      </div>
    </section>
  );
}
export default TelaQueEndireita;
