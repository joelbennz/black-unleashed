"use client";
import * as React from "react";
import Image from "next/image";
import { motion, useMotionValueEvent, useReducedMotion, useScroll, useTransform } from "motion/react";

export type MidiaQueCresceProps = {
  /** endereço de um vídeo (.mp4/.webm) ou de uma imagem */
  midia: string;
  poster?: string;
  titulo: string;
  alt?: string;
  className?: string;
};

const ehVideo = (s: string) => /\.(mp4|webm|mov|m4v)(\?|#|$)/i.test(s) || s.startsWith("data:video");

function Midia({ midia, poster, alt, controles }: { midia: string; poster?: string; alt: string; controles: boolean }) {
  if (ehVideo(midia)) {
    return (
      <video
        className="absolute inset-0 h-full w-full object-cover"
        src={midia}
        poster={poster}
        muted
        loop
        playsInline
        preload="none"
        controls={controles}
        aria-label={alt}
        data-midia-video
      />
    );
  }
  return <Image src={midia} alt={alt} fill sizes="100vw" className="object-cover" />;
}

/** H2 · mídia que cresce. A mídia pequena no centro cresce até a tela cheia conforme a rolagem; o título se abre para os lados. */
export function MidiaQueCresce({ midia, poster, titulo, alt = "", className = "" }: MidiaQueCresceProps) {
  const reduzir = useReducedMotion();
  const ref = React.useRef<HTMLElement>(null);
  const box = React.useRef<HTMLDivElement>(null);
  const [cheio, setCheio] = React.useState(false);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start start", "end end"] });
  const p = useTransform(scrollYProgress, [0, 0.7], [0, 1], { clamp: true });

  const largura = useTransform(p, (v) => `calc(min(86%, 560px) * ${1 - v} + 100% * ${v})`);
  const altura = useTransform(p, (v) => `calc(38% * ${1 - v} + 100% * ${v})`);
  const margem = useTransform(p, (v) => `${6 * (1 - v)}svh`);
  const raio = useTransform(p, (v) => `${20 * (1 - v)}px`);
  const esq = useTransform(p, [0, 1], ["0%", "-70%"]);
  const dir = useTransform(p, [0, 1], ["0%", "70%"]);
  const opac = useTransform(p, [0, 0.6], [1, 0]);

  useMotionValueEvent(p, "change", (v) => {
    setCheio(v > 0.97);
    const el = box.current?.querySelector<HTMLVideoElement>("[data-midia-video]");
    if (el) {
      if (v > 0.02) el.play().catch(() => {});
      else el.pause();
    }
  });

  const palavras = titulo.split(" ");
  const meio = Math.ceil(palavras.length / 2);
  const a = palavras.slice(0, meio).join(" ");
  const b = palavras.slice(meio).join(" ");
  const classeTitulo = "text-balance text-center text-[clamp(1.9rem,5.6vw,4.5rem)] font-bold leading-[1.08] tracking-tight";

  if (reduzir) {
    return (
      <section className={`bg-background px-5 py-16 text-foreground sm:py-24 ${className}`}>
        <h1 className={`mx-auto max-w-4xl ${classeTitulo}`}>{titulo}</h1>
        <div ref={box} className="relative mx-auto mt-10 aspect-video w-full max-w-5xl overflow-hidden rounded-xl bg-muted">
          <Midia midia={midia} poster={poster} alt={alt} controles />
        </div>
      </section>
    );
  }

  return (
    <section ref={ref} className={`relative h-[260svh] bg-background text-foreground ${className}`}>
      <div className="sticky top-0 h-svh overflow-hidden">
        <h1 className="absolute inset-x-0 top-[9svh] z-10 mx-auto flex max-w-5xl flex-wrap justify-center gap-x-[0.3em] px-5">
          <span className="sr-only">{titulo}</span>
          <motion.span aria-hidden className={`${classeTitulo} inline-block`} style={{ x: esq, opacity: opac }}>
            {a}
          </motion.span>
          <motion.span aria-hidden className={`${classeTitulo} inline-block`} style={{ x: dir, opacity: opac }}>
            {b}
          </motion.span>
        </h1>
        <div className="absolute inset-0 flex items-end justify-center">
          <motion.div
            ref={box}
            className="relative overflow-hidden bg-muted shadow-2xl"
            style={{ width: largura, height: altura, marginBottom: margem, borderRadius: raio }}
          >
            <Midia midia={midia} poster={poster} alt={alt} controles={cheio} />
          </motion.div>
        </div>
      </div>
    </section>
  );
}
export default MidiaQueCresce;
