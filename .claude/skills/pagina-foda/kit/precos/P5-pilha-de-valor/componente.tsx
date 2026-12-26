"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";
import { Check } from "lucide-react";

export type ItemValor = { nome: string; /** Valor numérico do item (para somar). */ valor: number };

export type PilhaDeValorProps = {
  itens: ItemValor[];
  /** Preço final, em número. */
  precoFinal: number;
  /** Rótulo da linha do total somado. */
  rotuloTotal: string;
  /** Rótulo do preço final. */
  rotuloPreco: string;
  /** Botão final. Opcional. */
  cta?: { texto: string; href: string };
  /** Formata números como texto. Padrão: reais em pt-BR. */
  formatar?: (n: number) => string;
  className?: string;
};

const brl = (n: number) => n.toLocaleString("pt-BR", { style: "currency", currency: "BRL", maximumFractionDigits: 0 });

function useContagem(alvo: number, reduzir: boolean) {
  const [v, setV] = React.useState(reduzir ? alvo : 0);
  const atual = React.useRef(v);
  React.useEffect(() => {
    if (reduzir) { atual.current = alvo; setV(alvo); return; }
    const de = atual.current; const t0 = performance.now(); let raf = 0;
    const passo = (t: number) => {
      const p = Math.min(1, (t - t0) / 500);
      const x = de + (alvo - de) * (1 - Math.pow(1 - p, 3));
      atual.current = x; setV(x);
      if (p < 1) raf = requestAnimationFrame(passo);
    };
    raf = requestAnimationFrame(passo);
    return () => cancelAnimationFrame(raf);
  }, [alvo, reduzir]);
  return v;
}

/** P5 · pilha de valor. Ao rolar, os itens entram um por um e o total soma até o preço final. */
export function PilhaDeValor({ itens, precoFinal, rotuloTotal, rotuloPreco, cta, formatar = brl, className = "" }: PilhaDeValorProps) {
  const reduzir = !!useReducedMotion();
  const [vistos, setVistos] = React.useState<Set<number>>(() => (reduzir ? new Set(itens.map((_, i) => i)) : new Set()));

  React.useEffect(() => {
    if (reduzir) setVistos(new Set(itens.map((_, i) => i)));
  }, [reduzir, itens]);

  const marcar = (i: number) => setVistos((s) => (s.has(i) ? s : new Set(s).add(i)));
  const soma = itens.reduce((t, it, i) => (vistos.has(i) ? t + it.valor : t), 0);
  const completo = vistos.size >= itens.length;
  const somaAnimada = useContagem(soma, reduzir);
  const totalCheio = itens.reduce((t, it) => t + it.valor, 0);

  return (
    <div className={`mx-auto w-full max-w-xl px-4 ${className}`}>
      <ul className="space-y-3">
        {itens.map((it, i) => (
          <motion.li
            key={it.nome + i}
            initial={reduzir ? false : { opacity: 0, y: 24, scale: 0.97 }}
            whileInView={{ opacity: 1, y: 0, scale: 1 }}
            viewport={{ once: true, amount: 0.8 }}
            onViewportEnter={() => marcar(i)}
            transition={{ duration: 0.45, ease: "easeOut" }}
            className="flex items-center gap-3 rounded-lg border border-border bg-card px-4 py-4"
          >
            <span className="flex size-6 shrink-0 items-center justify-center rounded-full bg-accent text-accent-foreground">
              <Check aria-hidden className="size-4" strokeWidth={3} />
            </span>
            <span className="flex-1 text-sm font-medium">{it.nome}</span>
            <s className="text-sm tabular-nums text-muted-foreground">{formatar(it.valor)}</s>
          </motion.li>
        ))}
      </ul>

      <div className="sticky bottom-4 z-10 mt-6 rounded-xl border border-border bg-card/95 p-5 shadow-lg backdrop-blur" aria-live="polite">
        <div className="flex items-baseline justify-between gap-4 text-sm text-muted-foreground">
          <span>{rotuloTotal}</span>
          <s className="text-lg font-semibold tabular-nums">
            <span aria-hidden>{formatar(Math.round(somaAnimada))}</span>
            <span className="sr-only">{formatar(completo ? totalCheio : soma)}</span>
          </s>
        </div>
        <motion.div
          initial={false}
          animate={completo || reduzir ? { opacity: 1, height: "auto" } : { opacity: 0, height: 0 }}
          transition={{ duration: reduzir ? 0 : 0.4 }}
          className="overflow-hidden"
          aria-hidden={!completo && !reduzir}
        >
          <div className="mt-3 border-t border-border pt-3">
            <p className="text-sm text-muted-foreground">{rotuloPreco}</p>
            <p className="text-5xl font-black tracking-tight text-accent">{formatar(precoFinal)}</p>
            {cta ? (
              <a
                href={cta.href}
                className="mt-4 flex w-full items-center justify-center rounded-lg bg-primary px-6 py-4 font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
              >
                {cta.texto}
              </a>
            ) : null}
          </div>
        </motion.div>
      </div>
    </div>
  );
}
export default PilhaDeValor;
