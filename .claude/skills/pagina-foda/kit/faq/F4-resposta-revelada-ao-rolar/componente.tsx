"use client";
import * as React from "react";
import { motion, useReducedMotion, useScroll, useTransform } from "motion/react";

export type PerguntaRevelada = { pergunta: string; resposta: string };
export type RespostaReveladaAoRolarProps = {
  titulo?: string;
  subtitulo?: string;
  itens: PerguntaRevelada[];
  className?: string;
};

function Item({ item, reduzir }: { item: PerguntaRevelada; reduzir: boolean }) {
  const ref = React.useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start 92%", "start 55%"] });
  const opacidade = useTransform(scrollYProgress, [0, 1], [0.12, 1]);
  const desfoque = useTransform(scrollYProgress, [0, 1], ["blur(6px)", "blur(0px)"]);
  const y = useTransform(scrollYProgress, [0, 1], [18, 0]);
  return (
    <div ref={ref} className="py-8 sm:py-10">
      <h3 className="text-xl font-semibold tracking-tight sm:text-2xl">{item.pergunta}</h3>
      <motion.p
        style={reduzir ? undefined : { opacity: opacidade, filter: desfoque, y }}
        className="mt-3 max-w-2xl text-pretty text-lg text-muted-foreground"
      >
        {item.resposta}
      </motion.p>
    </div>
  );
}

/** F4 · resposta revelada ao rolar. Lista longa: a resposta de cada pergunta passa de esmaecida a nítida conforme entra na tela. */
export function RespostaReveladaAoRolar({ titulo, subtitulo, itens, className = "" }: RespostaReveladaAoRolarProps) {
  const reduzir = !!useReducedMotion();
  return (
    <section className={`mx-auto w-full max-w-3xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-8">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <div className="divide-y divide-border">
        {itens.map((it, i) => (
          <Item key={i} item={it} reduzir={reduzir} />
        ))}
      </div>
    </section>
  );
}
export default RespostaReveladaAoRolar;
