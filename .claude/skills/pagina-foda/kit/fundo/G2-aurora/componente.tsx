"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";

export type AuroraProps = {
  children?: React.ReactNode;
  className?: string;
  /** Duração do ciclo em segundos. */
  ciclo?: number;
};

const manchas = [
  { cor: "var(--primary)", pos: "-top-1/4 -left-1/4", tam: "h-[70%] w-[70%]", de: [0, 0], via: ["30%", "18%"], escala: 1.15 },
  { cor: "var(--accent)", pos: "top-1/4 -right-1/4", tam: "h-[65%] w-[65%]", de: [0, 0], via: ["-28%", "22%"], escala: 1.2 },
  { cor: "var(--primary)", pos: "-bottom-1/3 left-1/4", tam: "h-[60%] w-[60%]", de: [0, 0], via: ["-20%", "-25%"], escala: 1.1 },
] as const;

/** G2 · aurora. Degradês grandes e desfocados que derivam devagar (ciclo de 20 s). */
export function Aurora({ children, className = "", ciclo = 20 }: AuroraProps) {
  const reduzir = useReducedMotion();
  return (
    <div className={`relative isolate overflow-hidden bg-background text-foreground ${className}`}>
      <div aria-hidden className="pointer-events-none absolute inset-0 -z-10 overflow-hidden">
        {manchas.map((m, i) => (
          <motion.div
            key={i}
            className={`absolute rounded-full ${m.pos} ${m.tam}`}
            style={{
              background: `radial-gradient(closest-side, color-mix(in oklab, ${m.cor} 55%, transparent), transparent)`,
              filter: "blur(60px)",
            }}
            animate={
              reduzir
                ? undefined
                : { x: ["0%", m.via[0], "0%"], y: ["0%", m.via[1], "0%"], scale: [1, m.escala, 1] }
            }
            transition={{ duration: ciclo, repeat: Infinity, ease: "easeInOut", delay: -i * (ciclo / 3) }}
          />
        ))}
        <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-background/60" />
      </div>
      <div className="relative">{children}</div>
    </div>
  );
}
export default Aurora;
