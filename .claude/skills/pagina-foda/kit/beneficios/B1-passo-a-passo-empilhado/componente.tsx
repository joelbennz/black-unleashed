"use client";
import * as React from "react";

export type PassoEmpilhado = { titulo: string; texto: string };
export type PassoAPassoEmpilhadoProps = {
  titulo?: string;
  subtitulo?: string;
  passos: PassoEmpilhado[];
  /** distância do topo (px) onde o primeiro cartão fica preso. Padrão 96. */
  topo?: number;
  /** quanto cada cartão seguinte fica mais abaixo do anterior (px). Padrão 18. */
  degrau?: number;
  className?: string;
};

/** B1 · passo a passo empilhado. Cartões numerados presos no topo que se empilham ao rolar. Em "reduzir movimento" a pilha vira lista comum. */
export function PassoAPassoEmpilhado({ titulo, subtitulo, passos, topo = 96, degrau = 18, className = "" }: PassoAPassoEmpilhadoProps) {
  return (
    <section className={`mx-auto w-full max-w-3xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <ol className="m-0 list-none p-0">
        {passos.map((p, i) => (
          <li
            key={i}
            className="sticky mb-10 last:mb-0 motion-reduce:static"
            style={{ top: topo + i * degrau, zIndex: i + 1 }}
          >
            <article className="flex gap-4 rounded-xl border border-border bg-card p-5 text-card-foreground shadow-[0_18px_40px_-24px_color-mix(in_oklab,var(--primary)_55%,transparent)] sm:gap-6 sm:p-8">
              <span
                aria-hidden
                className="flex size-12 shrink-0 items-center justify-center rounded-full bg-primary text-xl font-bold text-primary-foreground sm:size-14 sm:text-2xl"
              >
                {i + 1}
              </span>
              <div className="min-w-0">
                <h3 className="text-xl font-semibold leading-snug sm:text-2xl">
                  <span className="sr-only">Passo {i + 1}: </span>
                  {p.titulo}
                </h3>
                <p className="mt-2 text-pretty text-muted-foreground">{p.texto}</p>
              </div>
            </article>
          </li>
        ))}
      </ol>
    </section>
  );
}
export default PassoAPassoEmpilhado;
