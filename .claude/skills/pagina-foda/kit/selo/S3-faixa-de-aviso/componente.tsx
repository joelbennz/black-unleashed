"use client";
import * as React from "react";
import { X } from "lucide-react";
import { motion, useReducedMotion } from "motion/react";

export type FaixaAvisoProps = {
  texto: string;
  /** Texto do link (ex.: "Ver agora"). */
  linkTexto?: string;
  href?: string;
  /** Chamado ao fechar. */
  onFechar?: () => void;
  className?: string;
};

/** S3 · faixa fina de aviso no topo, com brilho passando, link e botão de fechar. */
export function FaixaAviso({ texto, linkTexto, href, onFechar, className = "" }: FaixaAvisoProps) {
  const reduzir = useReducedMotion();
  const [aberta, setAberta] = React.useState(true);
  if (!aberta) return null;
  return (
    <div role="region" aria-label="Aviso" className={`relative isolate overflow-hidden bg-primary text-primary-foreground ${className}`}>
      {!reduzir && (
        <motion.span
          aria-hidden
          className="pointer-events-none absolute inset-y-0 -z-10 w-1/3 -skew-x-12"
          style={{ backgroundImage: "linear-gradient(90deg, transparent, color-mix(in oklab, var(--primary-foreground) 35%, transparent), transparent)" }}
          initial={{ left: "-40%" }}
          animate={{ left: "120%" }}
          transition={{ duration: 1.8, ease: "easeInOut", repeat: Infinity, repeatDelay: 2.5 }}
        />
      )}
      <div className="mx-auto flex max-w-6xl items-center justify-center gap-x-3 gap-y-0.5 px-10 py-2 text-center text-sm font-medium">
        <p className="flex flex-wrap items-center justify-center gap-x-2">
          <span>{texto}</span>
          {linkTexto && href && (
            <a href={href} className="font-bold underline underline-offset-4 hover:no-underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
              {linkTexto}
            </a>
          )}
        </p>
      </div>
      <button
        type="button"
        aria-label="Fechar aviso"
        onClick={() => { setAberta(false); onFechar?.(); }}
        className="absolute right-2 top-1/2 inline-flex size-8 -translate-y-1/2 items-center justify-center rounded-md hover:bg-primary-foreground/15 focus-visible:outline-2 focus-visible:outline-ring"
      >
        <X aria-hidden className="size-4" />
      </button>
    </div>
  );
}
export default FaixaAviso;
