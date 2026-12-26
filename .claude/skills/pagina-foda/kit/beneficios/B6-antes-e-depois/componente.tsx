"use client";
import * as React from "react";
import Image from "next/image";

export type AntesEDepoisProps = {
  antes: string;
  depois: string;
  altAntes: string;
  altDepois: string;
  rotuloAntes?: string;
  rotuloDepois?: string;
  /** posição inicial da barra, 0 a 100. Padrão 50. */
  posicao?: number;
  /** proporção do quadro, ex. "16/10". Padrão "16/10". */
  proporcao?: string;
  className?: string;
};

/** B6 · antes e depois. Duas imagens sobrepostas e uma barra arrastável (mouse, toque ou setas do teclado). */
export function AntesEDepois({
  antes, depois, altAntes, altDepois, rotuloAntes = "Antes", rotuloDepois = "Depois", posicao = 50, proporcao = "16/10", className = "",
}: AntesEDepoisProps) {
  const [pos, setPos] = React.useState(Math.min(100, Math.max(0, posicao)));
  const ref = React.useRef<HTMLDivElement>(null);
  const arrastando = React.useRef(false);

  const mover = (clientX: number) => {
    const r = ref.current?.getBoundingClientRect();
    if (!r || r.width === 0) return;
    setPos(Math.min(100, Math.max(0, ((clientX - r.left) / r.width) * 100)));
  };

  return (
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
        if (e.key === "ArrowLeft") { e.preventDefault(); setPos((p) => Math.max(0, p - passo)); }
        else if (e.key === "ArrowRight") { e.preventDefault(); setPos((p) => Math.min(100, p + passo)); }
        else if (e.key === "Home") { e.preventDefault(); setPos(0); }
        else if (e.key === "End") { e.preventDefault(); setPos(100); }
      }}
      style={{ aspectRatio: proporcao, touchAction: "pan-y" }}
      className={`relative w-full cursor-ew-resize select-none overflow-hidden rounded-xl border border-border bg-muted focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring ${className}`}
    >
      <Image src={depois} alt={altDepois} fill sizes="100vw" draggable={false} className="pointer-events-none object-cover" />
      <div className="pointer-events-none absolute inset-0" style={{ clipPath: `inset(0 ${100 - pos}% 0 0)` }}>
        <Image src={antes} alt={altAntes} fill sizes="100vw" draggable={false} className="object-cover" />
      </div>

      <span className="pointer-events-none absolute left-3 top-3 rounded-full bg-background/80 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-foreground backdrop-blur">{rotuloAntes}</span>
      <span className="pointer-events-none absolute right-3 top-3 rounded-full bg-background/80 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-foreground backdrop-blur">{rotuloDepois}</span>

      <div className="pointer-events-none absolute inset-y-0 w-0.5 -translate-x-1/2 bg-primary" style={{ left: `${pos}%` }}>
        <span aria-hidden className="absolute left-1/2 top-1/2 flex size-11 -translate-x-1/2 -translate-y-1/2 items-center justify-center rounded-full border-2 border-background bg-primary text-primary-foreground shadow-lg">
          <svg viewBox="0 0 24 24" className="size-5" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6" /></svg>
        </span>
      </div>
    </div>
  );
}
export default AntesEDepois;
