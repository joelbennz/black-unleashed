"use client";
import * as React from "react";
import { motion, useReducedMotion } from "motion/react";

export type LinhasFluindoProps = {
  children?: React.ReactNode;
  className?: string;
  /** Segundos para a camada do fundo dar uma volta (a da frente é mais rápida). */
  velocidade?: number;
};

/** Curva que se repete a cada 600 unidades, para a camada poder deslizar sem emenda. */
function curva(y: number, amp: number, fase: number) {
  let d = `M -600 ${y}`;
  for (let x = -600; x < 1800; x += 300) {
    const f = ((x + fase) % 600 === 0 ? 1 : -1) * amp;
    d += ` C ${x + 100} ${y + f}, ${x + 200} ${y + f}, ${x + 300} ${y}`;
  }
  return d;
}

type Camada = { linhas: { y: number; amp: number; fase: number }[]; opacidade: number; largura: number; mult: number; cor: string; blur: number };

const camadas: Camada[] = [
  { linhas: [{ y: 90, amp: 60, fase: 0 }, { y: 160, amp: 80, fase: 300 }, { y: 240, amp: 50, fase: 0 }, { y: 330, amp: 90, fase: 300 }], opacidade: 0.35, largura: 1, mult: 1, cor: "var(--primary)", blur: 1.5 },
  { linhas: [{ y: 120, amp: 90, fase: 300 }, { y: 210, amp: 70, fase: 0 }, { y: 300, amp: 100, fase: 300 }], opacidade: 0.7, largura: 1.5, mult: 0.55, cor: "var(--accent)", blur: 0 },
];

/** G3 · linhas fluindo. Curvas finas que se movem devagar, em duas profundidades. */
export function LinhasFluindo({ children, className = "", velocidade = 40 }: LinhasFluindoProps) {
  const reduzir = useReducedMotion();
  return (
    <div className={`relative isolate overflow-hidden bg-background text-foreground ${className}`}>
      <div aria-hidden className="pointer-events-none absolute inset-0 -z-10">
        {camadas.map((c, i) => (
          <svg
            key={i}
            viewBox="0 0 1200 420"
            preserveAspectRatio="none"
            className="absolute inset-0 h-full w-full"
            style={{ opacity: c.opacidade, filter: c.blur ? `blur(${c.blur}px)` : undefined }}
          >
            <motion.g
              animate={reduzir ? undefined : { x: [0, -600] }}
              transition={{ duration: velocidade * c.mult, repeat: Infinity, ease: "linear" }}
            >
              {c.linhas.map((l, j) => (
                <path key={j} d={curva(l.y, l.amp, l.fase)} fill="none" stroke={c.cor} strokeWidth={c.largura} vectorEffect="non-scaling-stroke" />
              ))}
            </motion.g>
          </svg>
        ))}
        <div className="absolute inset-0 bg-gradient-to-r from-background via-transparent to-background" />
      </div>
      <div className="relative">{children}</div>
    </div>
  );
}
export default LinhasFluindo;
