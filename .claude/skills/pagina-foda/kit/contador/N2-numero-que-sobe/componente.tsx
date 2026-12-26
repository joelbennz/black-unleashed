"use client";
import * as React from "react";
import { animate, useInView, useReducedMotion } from "motion/react";

export type NumeroQueSobeProps = {
  valor: number;
  prefixo?: string;
  sufixo?: string;
  /** Casas decimais. */
  casas?: number;
  /** Duração em segundos. */
  duracao?: number;
  /** Locale para separadores (milhar e decimal). */
  locale?: string;
  /** Legenda abaixo do número. */
  legenda?: string;
  className?: string;
};

/** N2 · conta de zero até o valor quando entra na tela (uma vez). */
export function NumeroQueSobe({ valor, prefixo = "", sufixo = "", casas = 0, duracao = 2, locale = "pt-BR", legenda, className = "" }: NumeroQueSobeProps) {
  const reduzir = useReducedMotion();
  const ref = React.useRef<HTMLSpanElement>(null);
  const visivel = useInView(ref, { once: true, amount: 0.4 });
  const fmt = React.useMemo(() => new Intl.NumberFormat(locale, { minimumFractionDigits: casas, maximumFractionDigits: casas }), [locale, casas]);
  const [n, setN] = React.useState(reduzir ? valor : 0);

  React.useEffect(() => {
    if (reduzir) { setN(valor); return; }
    if (!visivel) return;
    const c = animate(0, valor, { duration: duracao, ease: [0.16, 1, 0.3, 1], onUpdate: setN });
    return () => c.stop();
  }, [visivel, reduzir, valor, duracao]);

  const final = `${prefixo}${fmt.format(valor)}${sufixo}`;
  return (
    <span ref={ref} className={`inline-flex flex-col items-center ${className}`}>
      <span className="sr-only">{final}</span>
      <span aria-hidden className="whitespace-nowrap text-4xl font-extrabold tabular-nums leading-none text-foreground sm:text-5xl">
        {prefixo}{fmt.format(n)}{sufixo}
      </span>
      {legenda && <span className="mt-2 text-sm text-muted-foreground">{legenda}</span>}
    </span>
  );
}
export default NumeroQueSobe;
