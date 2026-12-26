"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";
import { Check } from "lucide-react";

export type OfertaUnicaProps = {
  /** Selo pequeno no topo do cartão (ex.: oferta de lançamento). Opcional. */
  selo?: string;
  nome: string;
  /** Preço cheio, aparece riscado. Texto já formatado. */
  de?: string;
  /** Preço da oferta. Texto já formatado. */
  por: string;
  /** Linha de parcelamento abaixo do preço. Opcional. */
  parcelas?: string;
  itens: string[];
  cta: { texto: string; href: string };
  garantia?: string;
  className?: string;
};

/** P1 · oferta única. Um cartão central com borda de luz que circula. */
export function OfertaUnica({ selo, nome, de, por, parcelas, itens, cta, garantia, className = "" }: OfertaUnicaProps) {
  const reduzir = useReducedMotion();
  return (
    <div className={`relative mx-auto w-full max-w-md ${className}`}>
      <div className="relative overflow-hidden rounded-xl p-[2px]">
        {/* Luz que circula na borda */}
        <motion.div
          aria-hidden
          className="absolute left-1/2 top-1/2 aspect-square w-[200%] -translate-x-1/2 -translate-y-1/2"
          style={{
            background:
              "conic-gradient(from 0deg, transparent 0deg, transparent 220deg, color-mix(in oklab, var(--primary) 30%, transparent) 280deg, var(--accent) 340deg, transparent 360deg)",
          }}
          animate={reduzir ? { rotate: 40 } : { rotate: 360 }}
          transition={reduzir ? { duration: 0 } : { duration: 6, ease: "linear", repeat: Infinity }}
        />
        <div className="relative rounded-[calc(var(--radius)+2px)] bg-card p-7 text-card-foreground sm:p-9">
          {selo ? (
            <p className="mb-4 inline-block rounded-full bg-accent px-3 py-1 text-xs font-semibold uppercase tracking-wide text-accent-foreground">
              {selo}
            </p>
          ) : null}
          <h3 className="text-2xl font-bold">{nome}</h3>
          <div className="mt-5">
            {de ? (
              <p className="text-sm text-muted-foreground">
                De <s>{de}</s> por
              </p>
            ) : null}
            <p className="text-5xl font-black tracking-tight">{por}</p>
            {parcelas ? <p className="mt-1 text-sm text-muted-foreground">{parcelas}</p> : null}
          </div>
          <ul className="mt-7 space-y-3">
            {itens.map((i) => (
              <li key={i} className="flex items-start gap-3 text-sm">
                <span className="mt-0.5 flex size-5 shrink-0 items-center justify-center rounded-full bg-accent text-accent-foreground">
                  <Check aria-hidden className="size-3.5" strokeWidth={3} />
                </span>
                <span>{i}</span>
              </li>
            ))}
          </ul>
          <a
            href={cta.href}
            className="mt-8 flex w-full items-center justify-center rounded-lg bg-primary px-6 py-4 text-base font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            {cta.texto}
          </a>
          {garantia ? <p className="mt-4 text-center text-xs text-muted-foreground">{garantia}</p> : null}
        </div>
      </div>
    </div>
  );
}
export default OfertaUnica;
