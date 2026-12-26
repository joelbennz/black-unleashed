"use client";
import * as React from "react";
import { useInView, useReducedMotion } from "motion/react";

export type CriterioBarra = {
  nome: string;
  /** valor nosso */
  nos: number;
  /** valor do concorrente */
  outro: number;
  /** texto mostrado no lugar do número (ex.: "2 dias"). Opcional. */
  rotuloNos?: string;
  rotuloOutro?: string;
};

export type BarrasLadoALadoProps = {
  criterios: CriterioBarra[];
  /** nome da nossa marca na legenda */
  nomeNos: string;
  /** nome do concorrente (ou "Outros") na legenda */
  nomeOutro: string;
  titulo?: string;
  subtitulo?: string;
  /** valor que enche a barra por inteiro. Padrão: o maior valor da lista. */
  maximo?: number;
  /** sufixo dos números quando não há rótulo, ex.: "%" */
  sufixo?: string;
  className?: string;
};

/** Q3 · barras lado a lado. Duas barras por critério, que crescem uma vez ao entrar na tela. */
export function BarrasLadoALado({
  criterios, nomeNos, nomeOutro, titulo, subtitulo, maximo, sufixo = "", className = "",
}: BarrasLadoALadoProps) {
  const ref = React.useRef<HTMLDivElement>(null);
  const visto = useInView(ref, { once: true, amount: 0.15 });
  const reduzir = useReducedMotion();
  const cheio = visto || !!reduzir;
  const teto = maximo ?? Math.max(1, ...criterios.flatMap((c) => [c.nos, c.outro]));
  const pct = (v: number) => Math.min(100, Math.max(0, (v / teto) * 100));

  return (
    <section ref={ref} className={`mx-auto w-full max-w-3xl px-4 py-16 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}

      <ul aria-label="Legenda" className="mb-8 flex flex-wrap justify-center gap-x-6 gap-y-2 text-sm">
        <li className="flex items-center gap-2"><span aria-hidden className="size-3 rounded-sm bg-primary" />{nomeNos}</li>
        <li className="flex items-center gap-2 text-muted-foreground"><span aria-hidden className="size-3 rounded-sm bg-muted-foreground/50" />{nomeOutro}</li>
      </ul>

      <ul className="flex flex-col gap-8">
        {criterios.map((c, i) => {
          const atraso = reduzir ? 0 : i * 120;
          const estilo = (v: number, extra: number) => ({
            width: cheio ? `${pct(v)}%` : "0%",
            transitionDelay: `${atraso + extra}ms`,
          });
          return (
            <li key={i}>
              <p className="mb-2 font-semibold">{c.nome}</p>
              <div className="flex flex-col gap-2">
                <div className="flex items-center gap-3">
                  <div className="h-7 flex-1 overflow-hidden rounded-md bg-muted">
                    <div
                      role="img"
                      aria-label={`${nomeNos}: ${c.rotuloNos ?? c.nos + sufixo}`}
                      style={estilo(c.nos, 0)}
                      className="h-full rounded-md bg-primary transition-[width] duration-1000 ease-out motion-reduce:transition-none"
                    />
                  </div>
                  <span className="w-20 shrink-0 text-right text-sm font-bold tabular-nums">{c.rotuloNos ?? `${c.nos}${sufixo}`}</span>
                </div>
                <div className="flex items-center gap-3">
                  <div className="h-7 flex-1 overflow-hidden rounded-md bg-muted">
                    <div
                      role="img"
                      aria-label={`${nomeOutro}: ${c.rotuloOutro ?? c.outro + sufixo}`}
                      style={estilo(c.outro, 150)}
                      className="h-full rounded-md bg-muted-foreground/50 transition-[width] duration-1000 ease-out motion-reduce:transition-none"
                    />
                  </div>
                  <span className="w-20 shrink-0 text-right text-sm tabular-nums text-muted-foreground">{c.rotuloOutro ?? `${c.outro}${sufixo}`}</span>
                </div>
              </div>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
export default BarrasLadoALado;
