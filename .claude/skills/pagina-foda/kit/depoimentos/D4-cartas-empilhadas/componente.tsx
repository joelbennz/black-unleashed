"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";
import { ChevronLeft, ChevronRight } from "lucide-react";

export type CartaPilha = { frase: string; nome: string; papel?: string };
export type CartasEmpilhadasProps = {
  depoimentos: CartaPilha[];
  className?: string;
};

const foco = "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

/**
 * D4 · cartas empilhadas. Arraste a carta de cima para o lado: ela vai para o fim da pilha.
 * Os botões "Anterior" e "Próximo" fazem o mesmo sem arrastar (teclado e leitor de tela).
 */
export function CartasEmpilhadas({ depoimentos, className = "" }: CartasEmpilhadasProps) {
  const reduzir = !!useReducedMotion();
  const [ordem, setOrdem] = React.useState(() => depoimentos.map((_, i) => i));
  const n = depoimentos.length;

  const proxima = () => setOrdem((o) => [...o.slice(1), o[0]]);
  const anterior = () => setOrdem((o) => [o[o.length - 1], ...o.slice(0, -1)]);
  const pos = (i: number) => ordem.indexOf(i);

  return (
    <section aria-roledescription="pilha de cartas" aria-label="Depoimentos" className={`mx-auto w-full max-w-md px-4 ${className}`}>
      <div className="grid pb-10 pt-2">
        {depoimentos.map((c, i) => {
          const p = pos(i);
          const topo = p === 0;
          const visivel = p < 3;
          return (
            <motion.figure
              key={i}
              className={`col-start-1 row-start-1 flex select-none flex-col justify-between rounded-xl border border-border bg-card p-6 shadow-lg ${topo ? "cursor-grab active:cursor-grabbing" : ""}`}
              style={{ zIndex: n - p, touchAction: "pan-y" }}
              drag={topo ? "x" : false}
              dragSnapToOrigin
              dragElastic={0.6}
              onDragEnd={(_, info) => {
                if (Math.abs(info.offset.x) > 90 || Math.abs(info.velocity.x) > 500) proxima();
              }}
              initial={false}
              animate={{
                y: p * 14,
                scale: 1 - p * 0.05,
                rotate: reduzir ? 0 : p === 0 ? 0 : p % 2 ? 2 : -2,
                opacity: visivel ? 1 : 0,
              }}
              transition={{ duration: reduzir ? 0 : 0.35, ease: "easeOut" }}
              aria-hidden={!topo}
              whileDrag={reduzir ? undefined : { rotate: 3 }}
            >
              <blockquote className="text-lg font-medium leading-snug">“{c.frase}”</blockquote>
              <figcaption className="mt-6">
                <span className="block font-semibold">{c.nome}</span>
                {c.papel ? <span className="block text-sm text-muted-foreground">{c.papel}</span> : null}
              </figcaption>
            </motion.figure>
          );
        })}
      </div>
      <div className="flex items-center justify-center gap-4">
        <button type="button" onClick={anterior} aria-label="Anterior" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted ${foco}`}>
          <ChevronLeft aria-hidden className="size-5" />
        </button>
        <span className="min-w-12 text-center text-sm tabular-nums text-muted-foreground" aria-live="polite">
          {ordem[0] + 1} / {n}
        </span>
        <button type="button" onClick={proxima} aria-label="Próximo" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted ${foco}`}>
          <ChevronRight aria-hidden className="size-5" />
        </button>
      </div>
    </section>
  );
}
export default CartasEmpilhadas;
