"use client";
import * as React from "react";
import Image from "next/image";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";
import { ChevronLeft, ChevronRight } from "lucide-react";

export type DepoimentoFoto = {
  foto: string;
  fotoAlt?: string;
  frase: string;
  nome: string;
  papel: string;
};
export type FotoETextoProps = {
  depoimentos: DepoimentoFoto[];
  className?: string;
};

const foco = "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

/** D1 · foto e texto. Um depoimento por vez; setas e pontos trocam, com troca suave. */
export function FotoETexto({ depoimentos, className = "" }: FotoETextoProps) {
  const reduzir = !!useReducedMotion();
  const [i, setI] = React.useState(0);
  const [dir, setDir] = React.useState(1);
  const n = depoimentos.length;
  const ir = (alvo: number) => { setDir(alvo >= i ? 1 : -1); setI(((alvo % n) + n) % n); };
  const d = depoimentos[i];
  const desloc = reduzir ? 0 : 24;

  return (
    <section aria-roledescription="carrossel" aria-label="Depoimentos" className={`mx-auto w-full max-w-5xl px-4 ${className}`}>
      <div className="grid items-center gap-8 md:grid-cols-2 md:gap-14">
        <div className="relative mx-auto aspect-[4/5] w-full max-w-sm overflow-hidden rounded-xl bg-muted md:max-w-none">
          <AnimatePresence initial={false} mode="popLayout">
            <motion.div
              key={i}
              className="absolute inset-0"
              initial={{ opacity: 0, scale: reduzir ? 1 : 1.04 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: reduzir ? 0 : 0.45 }}
            >
              <Image src={d.foto} alt={d.fotoAlt ?? d.nome} fill sizes="(min-width: 768px) 480px, 100vw" className="object-cover" />
            </motion.div>
          </AnimatePresence>
        </div>

        <div>
          <div aria-live="polite" className="min-h-[14rem]">
            <AnimatePresence initial={false} mode="wait">
              <motion.figure
                key={i}
                initial={{ opacity: 0, x: dir * desloc }}
                animate={{ opacity: 1, x: 0 }}
                exit={{ opacity: 0, x: -dir * desloc }}
                transition={{ duration: reduzir ? 0 : 0.3 }}
              >
                <blockquote className="text-xl font-medium leading-snug md:text-2xl">“{d.frase}”</blockquote>
                <figcaption className="mt-6">
                  <span className="block font-semibold">{d.nome}</span>
                  <span className="block text-sm text-muted-foreground">{d.papel}</span>
                </figcaption>
              </motion.figure>
            </AnimatePresence>
          </div>

          <div className="mt-8 flex items-center gap-4">
            <button type="button" onClick={() => ir(i - 1)} aria-label="Anterior" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted ${foco}`}>
              <ChevronLeft aria-hidden className="size-5" />
            </button>
            <button type="button" onClick={() => ir(i + 1)} aria-label="Próximo" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted ${foco}`}>
              <ChevronRight aria-hidden className="size-5" />
            </button>
            <div className="ml-2 flex items-center">
              {depoimentos.map((x, k) => (
                <button
                  key={x.nome + k}
                  type="button"
                  onClick={() => ir(k)}
                  aria-label={`Depoimento ${k + 1} de ${n}`}
                  aria-current={k === i}
                  className={`flex size-8 items-center justify-center rounded-full ${foco}`}
                >
                  <span className={`block h-2 rounded-full transition-all ${k === i ? "w-6 bg-primary" : "w-2 bg-border"}`} />
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
export default FotoETexto;
