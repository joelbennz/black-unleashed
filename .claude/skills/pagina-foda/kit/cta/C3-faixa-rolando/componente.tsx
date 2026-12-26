"use client";
import * as React from "react";

export type FaixaRolandoProps = { frase: string; texto: string; href: string; className?: string };

/** C3 · faixa rolando. Faixa larga com a frase repetida correndo na horizontal e, no centro, o botão. */
export function FaixaRolando({ frase, texto, href, className = "" }: FaixaRolandoProps) {
  const [pausado, setPausado] = React.useState(false);
  const bloco = Array.from({ length: 8 }, (_, i) => i);
  return (
    <section
      className={`relative overflow-hidden bg-primary py-14 text-primary-foreground sm:py-20 ${className}`}
      onPointerEnter={(e) => e.pointerType === "mouse" && setPausado(true)}
      onPointerLeave={(e) => e.pointerType === "mouse" && setPausado(false)}
      data-pausado={pausado}
    >
      <style>{`
        @keyframes kit-c3 { from { transform: translateX(0) } to { transform: translateX(-50%) } }
        .kit-c3-trilha { animation: kit-c3 40s linear infinite; }
        [data-pausado="true"] .kit-c3-trilha { animation-play-state: paused; }
        @media (prefers-reduced-motion: reduce) { .kit-c3-trilha { animation: none !important; } }
      `}</style>
      <p className="sr-only">{frase}</p>
      <div aria-hidden="true" className="overflow-hidden">
        <div className="kit-c3-trilha flex w-max items-center">
          {[...bloco, ...bloco].map((i, k) => (
            <span key={k} className="flex shrink-0 items-center whitespace-nowrap text-[clamp(2.5rem,9vw,7rem)] font-extrabold uppercase leading-none tracking-tight opacity-90">
              {frase}
              <span className="mx-[0.5em] inline-block size-[0.35em] rotate-45 bg-accent" />
            </span>
          ))}
        </div>
      </div>
      <div className="pointer-events-none absolute inset-0 flex items-center justify-center px-5">
        <a
          href={href}
          className="pointer-events-auto inline-flex items-center justify-center rounded-full bg-background px-8 py-4 text-base font-semibold text-foreground shadow-2xl transition hover:scale-105 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring motion-reduce:transition-none motion-reduce:hover:scale-100 sm:text-lg"
        >
          {texto}
        </a>
      </div>
    </section>
  );
}
export default FaixaRolando;
