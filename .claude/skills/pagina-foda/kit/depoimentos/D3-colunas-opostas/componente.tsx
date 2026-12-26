"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";

export type CartaoColuna = { frase: string; nome: string; papel?: string };
export type ColunasOpostasProps = {
  depoimentos: CartaoColuna[];
  /** Altura da área visível, em px. Padrão 640. */
  altura?: number;
  /** Segundos para uma volta. Padrão 45. */
  duracao?: number;
  className?: string;
};

function Cartao({ c }: { c: CartaoColuna }) {
  return (
    <figure className="rounded-xl border border-border bg-card p-5">
      <blockquote className="text-sm leading-relaxed">“{c.frase}”</blockquote>
      <figcaption className="mt-4">
        <span className="block text-sm font-semibold">{c.nome}</span>
        {c.papel ? <span className="block text-xs text-muted-foreground">{c.papel}</span> : null}
      </figcaption>
    </figure>
  );
}

function useColunas() {
  const [n, setN] = React.useState(3);
  React.useEffect(() => {
    const m3 = window.matchMedia("(min-width: 1024px)");
    const m2 = window.matchMedia("(min-width: 640px)");
    const ler = () => setN(m3.matches ? 3 : m2.matches ? 2 : 1);
    ler();
    m3.addEventListener("change", ler); m2.addEventListener("change", ler);
    return () => { m3.removeEventListener("change", ler); m2.removeEventListener("change", ler); };
  }, []);
  return n;
}

/**
 * D3 · colunas opostas. Colunas de cartões rolando na vertical, a do meio em sentido contrário,
 * com esmaecer no topo e na base. 3 colunas em tela larga, 2 em média, 1 no celular.
 */
export function ColunasOpostas({ depoimentos, altura = 640, duracao = 45, className = "" }: ColunasOpostasProps) {
  const reduzir = !!useReducedMotion();
  const n = useColunas();
  const colunas = Array.from({ length: n }, (_, k) => depoimentos.filter((_, i) => i % n === k));

  return (
    <div
      role="region"
      aria-label="Depoimentos"
      className={`mx-auto w-full max-w-5xl px-4 ${className}`}
    >
      <style>{`@keyframes colunas-opostas{from{transform:translateY(0)}to{transform:translateY(-50%)}}`}</style>
      <div
        className={`group grid gap-4 overflow-hidden [mask-image:linear-gradient(to_bottom,transparent,black_14%,black_86%,transparent)] ${reduzir ? "overflow-y-auto" : ""}`}
        style={{ height: altura, gridTemplateColumns: `repeat(${n}, minmax(0, 1fr))` }}
        tabIndex={reduzir ? 0 : undefined}
      >
        {colunas.map((col, k) => {
          const reversa = k % 2 === 1;
          return (
            <div key={k} className="min-w-0 overflow-hidden">
              <div
                className="flex flex-col gap-4 pb-4 group-hover:[animation-play-state:paused] group-focus-within:[animation-play-state:paused] group-active:[animation-play-state:paused]"
                style={reduzir ? undefined : {
                  animation: `colunas-opostas ${duracao + k * 6}s linear infinite`,
                  animationDirection: reversa ? "reverse" : "normal",
                }}
              >
                {col.map((c, i) => <Cartao key={"a" + i} c={c} />)}
                {reduzir ? null : col.map((c, i) => (
                  <div key={"b" + i} aria-hidden inert><Cartao c={c} /></div>
                ))}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
export default ColunasOpostas;
