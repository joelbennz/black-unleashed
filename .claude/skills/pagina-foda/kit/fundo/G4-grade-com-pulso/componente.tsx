"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";

export type GradeComPulsoProps = {
  children?: React.ReactNode;
  className?: string;
  /** Intervalo entre pulsos, em segundos. */
  intervalo?: number;
  /** Tamanho da célula da grade, em px. */
  celula?: number;
};

/** G4 · grade com pulso. Grade fina; a cada 4 s um círculo de luz se expande do centro e some, como sonar. */
export function GradeComPulso({ children, className = "", intervalo = 4, celula = 40 }: GradeComPulsoProps) {
  const reduzir = useReducedMotion();
  const duracao = intervalo * 0.75;
  const linha = "color-mix(in oklab, var(--foreground) 10%, transparent)";
  const mascara = "radial-gradient(ellipse at center, var(--foreground) 30%, transparent 75%)";
  return (
    <div className={`relative isolate overflow-hidden bg-background text-foreground ${className}`}>
      <div aria-hidden className="pointer-events-none absolute inset-0 -z-10">
        <div
          className="absolute inset-0"
          style={{
            backgroundImage: `linear-gradient(${linha} 1px, transparent 1px), linear-gradient(90deg, ${linha} 1px, transparent 1px)`,
            backgroundSize: `${celula}px ${celula}px`,
            backgroundPosition: "center",
            maskImage: mascara,
            WebkitMaskImage: mascara,
          }}
        />
        <div className="absolute inset-0 flex items-center justify-center">
          {reduzir ? (
            <div
              className="aspect-square w-[45%] rounded-full border border-primary/30"
              style={{ background: "radial-gradient(closest-side, transparent 70%, color-mix(in oklab, var(--primary) 15%, transparent))" }}
            />
          ) : (
            <motion.div
              className="aspect-square w-[90%] max-w-[60rem] rounded-full border border-primary/60"
              style={{
                background: "radial-gradient(closest-side, transparent 60%, color-mix(in oklab, var(--primary) 30%, transparent))",
                boxShadow: "0 0 40px color-mix(in oklab, var(--primary) 40%, transparent)",
              }}
              initial={{ scale: 0, opacity: 0.9 }}
              animate={{ scale: [0, 1], opacity: [0.9, 0] }}
              transition={{ duration: duracao, repeat: Infinity, repeatDelay: intervalo - duracao, ease: "easeOut" }}
            />
          )}
        </div>
      </div>
      <div className="relative">{children}</div>
    </div>
  );
}
export default GradeComPulso;
