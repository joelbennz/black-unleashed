"use client";
import * as React from "react";
import { motion, useMotionValue, useReducedMotion, useSpring, useTransform } from "motion/react";

export type SeloGarantiaProps = {
  /** Texto que corre em volta do selo (é repetido para fechar o círculo). */
  textoAnel: string;
  /** Destaque no centro (ex.: "7"). */
  destaque: string;
  /** Linha abaixo do destaque (ex.: "dias"). */
  legenda?: string;
  /** Tamanho em px (lado). */
  tamanho?: number;
  className?: string;
};

/** S1 · selo 3D de garantia. Inclina seguindo o ponteiro; no toque/sem mouse, balança de leve. */
export function SeloGarantia({ textoAnel, destaque, legenda, tamanho = 220, className = "" }: SeloGarantiaProps) {
  const reduzir = useReducedMotion();
  const id = React.useId().replace(/:/g, "");
  const ref = React.useRef<HTMLDivElement>(null);
  const px = useMotionValue(0);
  const py = useMotionValue(0);
  const sx = useSpring(px, { stiffness: 140, damping: 14 });
  const sy = useSpring(py, { stiffness: 140, damping: 14 });
  const rotY = useTransform(sx, [-1, 1], [-22, 22]);
  const rotX = useTransform(sy, [-1, 1], [22, -22]);
  const brilhoX = useTransform(sx, [-1, 1], ["20%", "80%"]);
  const brilhoY = useTransform(sy, [-1, 1], ["20%", "80%"]);
  const brilho = useTransform([brilhoX, brilhoY], ([x, y]) => `radial-gradient(circle at ${x} ${y}, color-mix(in oklab, var(--primary-foreground) 45%, transparent), transparent 55%)`);
  const [ponteiro, setPonteiro] = React.useState(false);

  const mover = (e: React.PointerEvent) => {
    if (reduzir || e.pointerType === "touch") return;
    const r = ref.current?.getBoundingClientRect();
    if (!r) return;
    setPonteiro(true);
    px.set(((e.clientX - r.left) / r.width) * 2 - 1);
    py.set(((e.clientY - r.top) / r.height) * 2 - 1);
  };
  const sair = () => { px.set(0); py.set(0); setPonteiro(false); };

  // balanço leve quando não há mouse sobre o selo (celular)
  React.useEffect(() => {
    if (reduzir || ponteiro) return;
    let raf = 0;
    const t0 = performance.now();
    const loop = (t: number) => {
      const s = (t - t0) / 1000;
      px.set(Math.sin(s * 1.1) * 0.35);
      py.set(Math.cos(s * 0.9) * 0.3);
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
  }, [reduzir, ponteiro, px, py]);

  const r = 100;
  const circulo = `M ${100 - r + 14},100 a ${r - 14},${r - 14} 0 1,1 ${(r - 14) * 2},0 a ${r - 14},${r - 14} 0 1,1 -${(r - 14) * 2},0`;
  const rep = `${textoAnel} • `.repeat(Math.max(1, Math.ceil(44 / (textoAnel.length + 3))));

  return (
    <div
      ref={ref}
      onPointerMove={mover}
      onPointerLeave={sair}
      className={`inline-block ${className}`}
      style={{ width: tamanho, height: tamanho, perspective: 800 }}
    >
      <motion.div
        role="img"
        aria-label={`${destaque}${legenda ? " " + legenda : ""}, ${textoAnel}`}
        style={{ rotateX: reduzir ? 0 : rotX, rotateY: reduzir ? 0 : rotY, transformStyle: "preserve-3d" }}
        className="relative size-full rounded-full border border-border bg-gradient-to-br from-primary to-accent text-primary-foreground shadow-[0_20px_50px_-12px_color-mix(in_oklab,var(--primary)_55%,transparent)]"
      >
        <svg viewBox="0 0 200 200" aria-hidden className="absolute inset-0 size-full" style={{ transform: "translateZ(18px)" }}>
          <defs><path id={id} d={circulo} /></defs>
          <circle cx="100" cy="100" r="96" fill="none" stroke="currentColor" strokeOpacity=".5" strokeWidth="1" strokeDasharray="2 3" />
          <circle cx="100" cy="100" r="64" fill="none" stroke="currentColor" strokeOpacity=".6" strokeWidth="1.5" />
          <text fill="currentColor" fontSize="12" fontWeight="700" letterSpacing="2.2" style={{ textTransform: "uppercase" }}>
            <textPath href={`#${id}`} textLength={2 * Math.PI * (r - 14) - 6} lengthAdjust="spacing">{rep}</textPath>
          </text>
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center text-center" style={{ transform: "translateZ(34px)" }}>
          <span className="text-5xl font-extrabold leading-none" style={{ fontSize: tamanho * 0.26 }}>{destaque}</span>
          {legenda && <span className="mt-1 font-semibold uppercase tracking-wider" style={{ fontSize: tamanho * 0.07 }}>{legenda}</span>}
        </div>
        <motion.span aria-hidden className="pointer-events-none absolute inset-0 rounded-full" style={{ backgroundImage: brilho }} />
      </motion.div>
    </div>
  );
}
export default SeloGarantia;
