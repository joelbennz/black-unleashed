"use client";
import * as React from "react";

export type PerguntaFaq = { pergunta: string; resposta: string };
export type SanfonaSimplesProps = {
  titulo?: string;
  subtitulo?: string;
  itens: PerguntaFaq[];
  /** índice aberto no início; -1 = todas fechadas. Padrão -1. */
  aberta?: number;
  className?: string;
};

/** F1 · sanfona simples. Uma aberta por vez; ícone +/− gira; a altura anima. */
export function SanfonaSimples({ titulo, subtitulo, itens, aberta = -1, className = "" }: SanfonaSimplesProps) {
  const id = React.useId();
  const [ativa, setAtiva] = React.useState(aberta);
  return (
    <section className={`mx-auto w-full max-w-3xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <div className="divide-y divide-border rounded-xl border border-border bg-card">
        {itens.map((it, i) => {
          const open = ativa === i;
          return (
            <div key={i}>
              <h3 className="m-0 text-base font-medium">
                <button
                  id={`${id}-b${i}`}
                  aria-expanded={open}
                  aria-controls={`${id}-r${i}`}
                  onClick={() => setAtiva(open ? -1 : i)}
                  className="flex w-full items-center justify-between gap-4 px-5 py-5 text-left transition-colors hover:bg-muted/60 focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring"
                >
                  <span className="text-pretty">{it.pergunta}</span>
                  <span aria-hidden className={`relative size-5 shrink-0 text-primary transition-transform duration-300 motion-reduce:transition-none ${open ? "rotate-180" : ""}`}>
                    <span className="absolute left-0 top-1/2 h-0.5 w-full -translate-y-1/2 rounded-full bg-current" />
                    <span className={`absolute left-1/2 top-0 h-full w-0.5 -translate-x-1/2 rounded-full bg-current transition-transform duration-300 motion-reduce:transition-none ${open ? "scale-y-0" : ""}`} />
                  </span>
                </button>
              </h3>
              <div className={`grid transition-[grid-template-rows] duration-300 ease-out motion-reduce:transition-none ${open ? "grid-rows-[1fr]" : "grid-rows-[0fr]"}`}>
                <div id={`${id}-r${i}`} role="region" aria-labelledby={`${id}-b${i}`} inert={!open} className="min-h-0 overflow-hidden">
                  <p className="px-5 pb-5 text-pretty text-muted-foreground">{it.resposta}</p>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}
export default SanfonaSimples;
