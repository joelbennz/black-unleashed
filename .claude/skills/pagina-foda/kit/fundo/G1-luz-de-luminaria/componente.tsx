"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";

export type LuzDeLuminariaProps = {
  children?: React.ReactNode;
  className?: string;
  /** Duração em segundos do acender da luz. */
  duracao?: number;
};

/** G1 · luz de luminária. Fundo escuro; um cone de luz acende sobre o conteúdo ao carregar. */
export function LuzDeLuminaria({ children, className = "", duracao = 1.6 }: LuzDeLuminariaProps) {
  const reduzir = useReducedMotion();
  const fim = { opacity: 1, scaleY: 1 };
  return (
    <div className={`relative isolate overflow-hidden bg-background text-foreground ${className}`}>
      <div aria-hidden className="pointer-events-none absolute inset-0 -z-10 flex justify-center">
        {/* cone */}
        <motion.div
          className="absolute top-0 h-[85%] w-[min(90%,52rem)] origin-top"
          style={{
            clipPath: "polygon(42% 0, 58% 0, 100% 100%, 0 100%)",
            background:
              "linear-gradient(to bottom, color-mix(in oklab, var(--primary) 55%, transparent), color-mix(in oklab, var(--primary) 12%, transparent) 60%, transparent)",
            filter: "blur(18px)",
          }}
          initial={reduzir ? fim : { opacity: 0, scaleY: 0.3 }}
          animate={reduzir ? fim : { opacity: [0, 0.9, 0.2, 1, 0.55, 1], scaleY: [0.3, 1, 1, 1, 1, 1] }}
          transition={{ duration: duracao, times: [0, 0.2, 0.3, 0.5, 0.62, 1], ease: "easeOut" }}
        />
        {/* foco da lâmpada */}
        <motion.div
          className="absolute -top-24 h-48 w-72 rounded-full"
          style={{ background: "color-mix(in oklab, var(--primary) 70%, transparent)", filter: "blur(50px)" }}
          initial={reduzir ? { opacity: 1 } : { opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: duracao }}
        />
        {/* poça de luz no chão */}
        <motion.div
          className="absolute bottom-[8%] h-40 w-[min(80%,40rem)] rounded-full"
          style={{ background: "radial-gradient(closest-side, color-mix(in oklab, var(--primary) 30%, transparent), transparent)" }}
          initial={reduzir ? { opacity: 1 } : { opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: duracao, delay: reduzir ? 0 : 0.3 }}
        />
      </div>
      <div className="relative">{children}</div>
    </div>
  );
}
export default LuzDeLuminaria;
