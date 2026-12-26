"use client";
import * as React from "react";
import Image from "next/image";
import { useReducedMotion } from "motion/react";

export type CartaoFaixa = {
  frase: string;
  nome: string;
  papel?: string;
  /** Foto pequena redonda. Opcional. */
  foto?: string;
};
export type FaixaRolandoProps = {
  depoimentos: CartaoFaixa[];
  /** Segundos para uma volta completa. Padrão 40. */
  duracao?: number;
  className?: string;
};

function Cartao({ c }: { c: CartaoFaixa }) {
  return (
    <figure className="flex w-72 shrink-0 flex-col justify-between rounded-xl border border-border bg-card p-5 sm:w-80">
      <blockquote className="text-sm leading-relaxed">“{c.frase}”</blockquote>
      <figcaption className="mt-5 flex items-center gap-3">
        {c.foto ? (
          <span className="relative size-10 shrink-0 overflow-hidden rounded-full bg-muted">
            <Image src={c.foto} alt="" fill sizes="40px" className="object-cover" />
          </span>
        ) : null}
        <span>
          <span className="block text-sm font-semibold">{c.nome}</span>
          {c.papel ? <span className="block text-xs text-muted-foreground">{c.papel}</span> : null}
        </span>
      </figcaption>
    </figure>
  );
}

/**
 * D2 · faixa rolando. Cartões curtos correndo na horizontal sem parar.
 * Pausa no hover, no foco e ao tocar (um toque pausa; outro toque retoma).
 * Com "reduzir movimento": vira uma fileira rolável à mão, sem animação.
 */
export function FaixaRolando({ depoimentos, duracao = 40, className = "" }: FaixaRolandoProps) {
  const reduzir = !!useReducedMotion();
  const [pausado, setPausado] = React.useState(false);

  if (reduzir) {
    return (
      <div className={`w-full overflow-x-auto px-4 py-2 ${className}`} role="region" aria-label="Depoimentos" tabIndex={0}>
        <div className="flex w-max gap-4">
          {depoimentos.map((c, i) => <Cartao key={c.nome + i} c={c} />)}
        </div>
      </div>
    );
  }

  return (
    <div
      role="region"
      aria-label="Depoimentos"
      className={`group relative w-full overflow-hidden py-2 [mask-image:linear-gradient(to_right,transparent,black_8%,black_92%,transparent)] ${className}`}
      onMouseEnter={() => setPausado(true)}
      onMouseLeave={() => setPausado(false)}
      onFocusCapture={() => setPausado(true)}
      onBlurCapture={() => setPausado(false)}
      onClick={(e) => { if (window.matchMedia("(hover: none)").matches) { e.stopPropagation(); setPausado((p) => !p); } }}
    >
      <style>{`@keyframes faixa-rolando{from{transform:translateX(0)}to{transform:translateX(-50%)}}`}</style>
      <div
        className="flex w-max gap-4 pr-4"
        style={{ animation: `faixa-rolando ${duracao}s linear infinite`, animationPlayState: pausado ? "paused" : "running" }}
      >
        {depoimentos.map((c, i) => <Cartao key={"a" + c.nome + i} c={c} />)}
        {depoimentos.map((c, i) => (
          <div key={"b" + c.nome + i} aria-hidden inert>
            <Cartao c={c} />
          </div>
        ))}
      </div>
    </div>
  );
}
export default FaixaRolando;
