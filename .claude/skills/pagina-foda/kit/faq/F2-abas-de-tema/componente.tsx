"use client";
import * as React from "react";

export type PerguntaFaqTema = { pergunta: string; resposta: string };
export type TemaFaq = { nome: string; itens: PerguntaFaqTema[] };
export type AbasDeTemaProps = {
  titulo?: string;
  subtitulo?: string;
  temas: TemaFaq[];
  className?: string;
};

/** F2 · abas de tema. Abas (Compra, Acesso, Garantia...) e, dentro de cada uma, uma sanfona (uma aberta por vez). */
export function AbasDeTema({ titulo, subtitulo, temas, className = "" }: AbasDeTemaProps) {
  const id = React.useId();
  const [tema, setTema] = React.useState(0);
  const [aberta, setAberta] = React.useState<number>(-1);
  const refs = React.useRef<(HTMLButtonElement | null)[]>([]);

  const trocar = (j: number) => { setTema(j); setAberta(-1); refs.current[j]?.focus(); };
  const onKey = (e: React.KeyboardEvent) => {
    const n = temas.length;
    if (e.key === "ArrowRight") { e.preventDefault(); trocar((tema + 1) % n); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); trocar((tema - 1 + n) % n); }
    else if (e.key === "Home") { e.preventDefault(); trocar(0); }
    else if (e.key === "End") { e.preventDefault(); trocar(n - 1); }
  };

  const atual = temas[tema];

  return (
    <section className={`mx-auto w-full max-w-3xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-8 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}

      <div role="tablist" aria-label={titulo ?? "Temas"} onKeyDown={onKey} className="mb-6 flex flex-wrap justify-center gap-2">
        {temas.map((t, i) => (
          <button
            key={i}
            ref={(el) => { refs.current[i] = el; }}
            role="tab"
            id={`${id}-t${i}`}
            aria-selected={tema === i}
            aria-controls={`${id}-p`}
            tabIndex={tema === i ? 0 : -1}
            onClick={() => { setTema(i); setAberta(-1); }}
            className={`rounded-full border px-4 py-2 text-sm font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring ${
              tema === i ? "border-primary bg-primary text-primary-foreground" : "border-border bg-card text-muted-foreground hover:text-foreground"
            }`}
          >
            {t.nome}
          </button>
        ))}
      </div>

      <div role="tabpanel" id={`${id}-p`} aria-labelledby={`${id}-t${tema}`} className="divide-y divide-border rounded-xl border border-border bg-card">
        {atual.itens.map((it, i) => {
          const open = aberta === i;
          return (
            <div key={`${tema}-${i}`}>
              <h3 className="m-0 text-base font-medium">
                <button
                  id={`${id}-b${i}`}
                  aria-expanded={open}
                  aria-controls={`${id}-r${i}`}
                  onClick={() => setAberta(open ? -1 : i)}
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
export default AbasDeTema;
