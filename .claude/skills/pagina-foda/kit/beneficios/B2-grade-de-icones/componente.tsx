"use client";
import * as React from "react";

export type BeneficioIcone = { icone: React.ReactNode; titulo: string; texto: string };
export type GradeDeIconesProps = {
  titulo?: string;
  subtitulo?: string;
  itens: BeneficioIcone[];
  className?: string;
};

/** B2 · grade de ícones. 3 colunas no desktop; no hover/foco/toque o cartão sobe 4 px e o ícone ganha a cor de destaque. */
export function GradeDeIcones({ titulo, subtitulo, itens, className = "" }: GradeDeIconesProps) {
  return (
    <section className={`mx-auto w-full max-w-6xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <ul className="m-0 grid list-none grid-cols-1 gap-4 p-0 sm:grid-cols-2 lg:grid-cols-3">
        {itens.map((it, i) => (
          <li key={i} className="group">
            <article
              tabIndex={0}
              className="h-full rounded-xl border border-border bg-card p-6 text-card-foreground transition-[transform,border-color] duration-300 hover:-translate-y-1 focus-visible:-translate-y-1 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring active:-translate-y-1 group-hover:border-accent motion-reduce:transition-none motion-reduce:hover:translate-y-0 motion-reduce:focus-visible:translate-y-0 motion-reduce:active:translate-y-0"
            >
              <span
                aria-hidden
                className="mb-4 flex size-12 items-center justify-center rounded-lg bg-muted text-foreground transition-colors duration-300 [&_svg]:size-6 group-hover:bg-accent group-hover:text-accent-foreground group-focus-within:bg-accent group-focus-within:text-accent-foreground group-active:bg-accent group-active:text-accent-foreground motion-reduce:transition-none"
              >
                {it.icone}
              </span>
              <h3 className="text-lg font-semibold">{it.titulo}</h3>
              <p className="mt-2 text-pretty text-muted-foreground">{it.texto}</p>
            </article>
          </li>
        ))}
      </ul>
    </section>
  );
}
export default GradeDeIcones;
