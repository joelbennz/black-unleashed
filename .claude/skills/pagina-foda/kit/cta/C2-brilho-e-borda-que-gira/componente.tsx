"use client";
import * as React from "react";

export type BrilhoEBordaProps = { texto: string; href: string; className?: string };

/** C2 · brilho e borda que gira. Brilho que passa a cada 3 s e borda de degradê girando devagar. */
export function BrilhoEBorda({ texto, href, className = "" }: BrilhoEBordaProps) {
  return (
    <a
      href={href}
      className={`kit-c2 group relative inline-flex overflow-hidden rounded-full p-[2px] focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring ${className}`}
    >
      <style>{`
        @keyframes kit-c2-gira { to { transform: rotate(360deg) } }
        @keyframes kit-c2-brilho { 0%, 55% { transform: translateX(-130%) skewX(-20deg) } 100% { transform: translateX(330%) skewX(-20deg) } }
        .kit-c2-borda { animation: kit-c2-gira 6s linear infinite; }
        .kit-c2-brilho { animation: kit-c2-brilho 3s ease-in-out infinite; }
        @media (prefers-reduced-motion: reduce) { .kit-c2-borda, .kit-c2-brilho { animation: none !important; } .kit-c2-brilho { display: none; } }
      `}</style>
      <span
        aria-hidden="true"
        className="kit-c2-borda absolute left-1/2 top-1/2 aspect-square w-[200%] -translate-x-1/2 -translate-y-1/2"
        style={{
          background:
            "conic-gradient(from 0deg, transparent 0deg, var(--primary) 90deg, var(--accent) 180deg, transparent 270deg, transparent 360deg)",
        }}
      />
      <span className="relative inline-flex items-center justify-center overflow-hidden rounded-full bg-primary px-8 py-4 text-base font-semibold text-primary-foreground transition group-hover:brightness-110">
        <span
          aria-hidden="true"
          className="kit-c2-brilho pointer-events-none absolute inset-y-0 left-0 w-1/4 bg-gradient-to-r from-transparent via-primary-foreground/40 to-transparent"
        />
        <span className="relative">{texto}</span>
      </span>
    </a>
  );
}
export default BrilhoEBorda;
