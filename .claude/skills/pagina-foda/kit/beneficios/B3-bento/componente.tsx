"use client";
import * as React from "react";

export type BentoTamanho = "grande" | "medio" | "pequeno";
export type BentoItem = {
  titulo: string;
  texto: string;
  /** ícone pequeno (ReactNode). */
  icone?: React.ReactNode;
  /** mini ilustração (ReactNode: svg, imagem, gradiente). Aparece nos blocos grande e médio. */
  ilustracao?: React.ReactNode;
  /** padrão: "pequeno". Receita sugerida: 1 grande, 2 médios, 4 pequenos. */
  tamanho?: BentoTamanho;
};
export type BentoProps = { titulo?: string; subtitulo?: string; itens: BentoItem[]; className?: string };

const span: Record<BentoTamanho, string> = {
  grande: "sm:col-span-2 lg:col-span-2 lg:row-span-2",
  medio: "sm:col-span-2 lg:col-span-2",
  pequeno: "",
};

/** B3 · bento. Blocos de tamanhos diferentes: 4 colunas no desktop, 2 no tablet, 1 no celular. */
export function Bento({ titulo, subtitulo, itens, className = "" }: BentoProps) {
  return (
    <section className={`mx-auto w-full max-w-6xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <ul className="m-0 grid list-none grid-cols-1 gap-4 p-0 sm:grid-cols-2 lg:auto-rows-[minmax(11rem,auto)] lg:grid-cols-4">
        {itens.map((it, i) => {
          const t = it.tamanho ?? "pequeno";
          return (
            <li key={i} className={`${span[t]} min-w-0`}>
              <article className="relative flex h-full flex-col overflow-hidden rounded-xl border border-border bg-card p-6 text-card-foreground">
                {t === "grande" && (
                  <div aria-hidden className="pointer-events-none absolute -right-16 -top-16 size-64 rounded-full bg-gradient-to-br from-primary/30 to-transparent blur-2xl" />
                )}
                <div className="relative flex flex-1 flex-col">
                  {it.icone && (
                    <span aria-hidden className="mb-4 flex size-10 items-center justify-center rounded-lg bg-primary text-primary-foreground [&_svg]:size-5">
                      {it.icone}
                    </span>
                  )}
                  <h3 className={`font-semibold ${t === "grande" ? "text-2xl sm:text-3xl" : "text-lg"}`}>{it.titulo}</h3>
                  <p className="mt-2 text-pretty text-muted-foreground">{it.texto}</p>
                  {it.ilustracao && t !== "pequeno" && (
                    <div aria-hidden className="mt-5 flex min-h-24 flex-1 items-end justify-center overflow-hidden rounded-md">
                      {it.ilustracao}
                    </div>
                  )}
                </div>
              </article>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
export default Bento;
