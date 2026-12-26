"use client";
import * as React from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";

export type PalavraQueTrocaProps = {
  selo?: string;
  antes: string;
  palavras: string[];
  depois?: string;
  subtitulo?: string;
  cta?: { texto: string; href: string };
  ctaSecundario?: { texto: string; href: string };
  /** intervalo da troca, em ms (padrão 2500) */
  intervalo?: number;
  className?: string;
};

/** H1 · palavra que troca. Título grande com uma palavra no meio que sobe e some, dando lugar à próxima. */
export function PalavraQueTroca({
  selo,
  antes,
  palavras,
  depois,
  subtitulo,
  cta,
  ctaSecundario,
  intervalo = 2500,
  className = "",
}: PalavraQueTrocaProps) {
  const reduzir = useReducedMotion();
  const [i, setI] = React.useState(0);

  React.useEffect(() => {
    if (reduzir || palavras.length < 2) return;
    const t = setInterval(() => setI((v) => (v + 1) % palavras.length), intervalo);
    return () => clearInterval(t);
  }, [reduzir, palavras.length, intervalo]);

  const atual = palavras[i] ?? "";

  return (
    <section className={`relative bg-background text-foreground ${className}`}>
      <div className="mx-auto flex max-w-5xl flex-col items-center px-5 py-20 text-center sm:py-28">
        {selo && (
          <span className="mb-6 inline-flex items-center rounded-full border border-border bg-muted px-4 py-1.5 text-xs font-medium tracking-wide text-muted-foreground">
            {selo}
          </span>
        )}
        <h1 className="text-balance text-[clamp(2rem,6.2vw,4.75rem)] font-bold leading-[1.08] tracking-tight">
          <span className="sr-only">
            {antes} {palavras.join(", ")} {depois}
          </span>
          <span aria-hidden="true">
            {antes}{" "}
            <span className="relative inline-block whitespace-nowrap align-baseline text-primary">
              <AnimatePresence mode="wait" initial={false}>
                <motion.span
                  key={atual}
                  className="inline-block"
                  initial={reduzir ? false : { y: "0.6em", opacity: 0, filter: "blur(6px)" }}
                  animate={{ y: 0, opacity: 1, filter: "blur(0px)" }}
                  exit={reduzir ? undefined : { y: "-0.6em", opacity: 0, filter: "blur(6px)" }}
                  transition={{ duration: 0.4, ease: [0.22, 1, 0.36, 1] }}
                >
                  {atual}
                </motion.span>
              </AnimatePresence>
            </span>
            {depois ? <> {depois}</> : null}
          </span>
        </h1>
        {subtitulo && (
          <p className="mt-6 max-w-2xl text-pretty text-base text-muted-foreground sm:text-lg">{subtitulo}</p>
        )}
        {(cta || ctaSecundario) && (
          <div className="mt-9 flex w-full flex-col items-stretch justify-center gap-3 sm:w-auto sm:flex-row">
            {cta && (
              <a
                href={cta.href}
                className="inline-flex items-center justify-center rounded-lg bg-primary px-7 py-3.5 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
              >
                {cta.texto}
              </a>
            )}
            {ctaSecundario && (
              <a
                href={ctaSecundario.href}
                className="inline-flex items-center justify-center rounded-lg border border-border px-7 py-3.5 text-base font-semibold text-foreground transition hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
              >
                {ctaSecundario.texto}
              </a>
            )}
          </div>
        )}
      </div>
    </section>
  );
}
export default PalavraQueTroca;
