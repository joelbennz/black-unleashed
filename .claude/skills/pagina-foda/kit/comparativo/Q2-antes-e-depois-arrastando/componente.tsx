"use client";
import * as React from "react";
import Image from "next/image";
import { useReducedMotion } from "motion/react";

export type AntesEDepoisLarguraTotalProps = {
  antes: string;
  depois: string;
  altAntes: string;
  altDepois: string;
  rotuloAntes?: string;
  rotuloDepois?: string;
  /** posição inicial da barra, 0 a 100. Padrão 50. */
  posicao?: number;
  /** proporção do quadro, ex. "21/9". Padrão "16/9". */
  proporcao?: string;
  /** altura máxima em CSS. Padrão "80vh". */
  alturaMaxima?: string;
  /** dica de uso exibida no fim; vazio esconde. */
  dica?: string;
  className?: string;
};

/** Q2 · antes e depois arrastando, em largura total. Duas imagens sobrepostas e uma barra arrastável (mouse, toque ou setas). */
export function AntesEDepoisLarguraTotal({
  antes, depois, altAntes, altDepois, rotuloAntes = "Antes", rotuloDepois = "Depois", posicao = 50,
  proporcao = "16/9", alturaMaxima = "80vh", dica, className = "",
}: AntesEDepoisLarguraTotalProps) {
  const reduzir = useReducedMotion() ?? false;
  const inicial = Math.min(100, Math.max(0, posicao));
  const [pos, setPos] = React.useState(inicial);
  const [suave, setSuave] = React.useState(false);
  const ref = React.useRef<HTMLDivElement>(null);
  const arrastando = React.useRef(false);
  const mexeu = React.useRef(false);

  const mover = (clientX: number) => {
    const r = ref.current?.getBoundingClientRect();
    if (!r || r.width === 0) return;
    mexeu.current = true;
    setSuave(false);
    setPos(Math.min(100, Math.max(0, ((clientX - r.left) / r.width) * 100)));
  };

  // Aceno de apresentação: quando entra na tela, a barra vai um pouco para o lado e volta, uma vez, se a pessoa ainda não mexeu.
  React.useEffect(() => {
    const el = ref.current;
    if (!el || reduzir || typeof IntersectionObserver === "undefined") return;
    const timers: number[] = [];
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      if (mexeu.current) return;
      setSuave(true);
      timers.push(window.setTimeout(() => { if (!mexeu.current) setPos(Math.min(95, inicial + 12)); }, 400));
      timers.push(window.setTimeout(() => { if (!mexeu.current) setPos(Math.max(5, inicial - 12)); }, 1100));
      timers.push(window.setTimeout(() => { if (!mexeu.current) setPos(inicial); }, 1800));
      timers.push(window.setTimeout(() => setSuave(false), 2500));
    }, { threshold: 0.6 });
    io.observe(el);
    return () => { io.disconnect(); timers.forEach(clearTimeout); };
  }, [reduzir, inicial]);

  const tecla = (fn: (p: number) => number) => { mexeu.current = true; setSuave(false); setPos(fn); };

  return (
    <figure className={`w-full ${className}`}>
      <div
        ref={ref}
        role="slider"
        tabIndex={0}
        aria-label={`${rotuloAntes} e ${rotuloDepois}: arraste para comparar`}
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={Math.round(pos)}
        aria-valuetext={`${Math.round(pos)}% de ${rotuloAntes.toLowerCase()} visível`}
        onPointerDown={(e) => { arrastando.current = true; e.currentTarget.setPointerCapture(e.pointerId); mover(e.clientX); }}
        onPointerMove={(e) => { if (arrastando.current) mover(e.clientX); }}
        onPointerUp={() => { arrastando.current = false; }}
        onPointerCancel={() => { arrastando.current = false; }}
        onKeyDown={(e) => {
          const passo = e.shiftKey ? 10 : 3;
          if (e.key === "ArrowLeft") { e.preventDefault(); tecla((p) => Math.max(0, p - passo)); }
          else if (e.key === "ArrowRight") { e.preventDefault(); tecla((p) => Math.min(100, p + passo)); }
          else if (e.key === "Home") { e.preventDefault(); tecla(() => 0); }
          else if (e.key === "End") { e.preventDefault(); tecla(() => 100); }
        }}
        style={{ aspectRatio: proporcao, maxHeight: alturaMaxima, touchAction: "pan-y" }}
        className="relative w-full cursor-ew-resize select-none overflow-hidden bg-muted focus-visible:outline-2 focus-visible:-outline-offset-4 focus-visible:outline-ring"
      >
        <Image src={depois} alt={altDepois} fill sizes="100vw" draggable={false} className="pointer-events-none object-cover" />
        <div
          className="pointer-events-none absolute inset-0"
          style={{ clipPath: `inset(0 ${100 - pos}% 0 0)`, transition: suave ? "clip-path 700ms ease-in-out" : "none" }}
        >
          <Image src={antes} alt={altAntes} fill sizes="100vw" draggable={false} className="object-cover" />
        </div>

        <span className="pointer-events-none absolute left-3 top-3 rounded-full bg-background/80 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-foreground backdrop-blur sm:left-6 sm:top-6 sm:px-4 sm:py-1.5 sm:text-sm">{rotuloAntes}</span>
        <span className="pointer-events-none absolute right-3 top-3 rounded-full bg-primary px-3 py-1 text-xs font-semibold uppercase tracking-wider text-primary-foreground sm:right-6 sm:top-6 sm:px-4 sm:py-1.5 sm:text-sm">{rotuloDepois}</span>

        <div
          className="pointer-events-none absolute inset-y-0 w-0.5 -translate-x-1/2 bg-primary"
          style={{ left: `${pos}%`, transition: suave ? "left 700ms ease-in-out" : "none", boxShadow: "0 0 18px color-mix(in oklab, var(--primary) 60%, transparent)" }}
        >
          <span aria-hidden className="absolute left-1/2 top-1/2 flex size-12 -translate-x-1/2 -translate-y-1/2 items-center justify-center rounded-full border-2 border-background bg-primary text-primary-foreground shadow-lg">
            <svg viewBox="0 0 24 24" className="size-5" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6" /></svg>
          </span>
        </div>
      </div>
      {dica ? <figcaption className="px-4 pt-3 text-center text-sm text-muted-foreground">{dica}</figcaption> : null}
    </figure>
  );
}
export default AntesEDepoisLarguraTotal;
