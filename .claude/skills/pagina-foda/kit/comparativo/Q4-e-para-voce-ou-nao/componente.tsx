import * as React from "react";
import { Check, X } from "lucide-react";

export type EParaVoceProps = {
  /** título da seção (opcional) */
  titulo?: string;
  subtitulo?: string;
  /** título da coluna positiva, ex.: "É para você se" */
  tituloSim: string;
  /** título da coluna negativa, ex.: "Não é para você se" */
  tituloNao: string;
  sim: string[];
  nao: string[];
  className?: string;
};

/** Q4 · é para você / não é. Duas listas lado a lado (no celular, uma sobre a outra). */
export function EParaVoce({ titulo, subtitulo, tituloSim, tituloNao, sim, nao, className = "" }: EParaVoceProps) {
  return (
    <section className={`mx-auto w-full max-w-4xl px-4 py-16 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <div className="grid gap-4 md:grid-cols-2 md:gap-6">
        <div className="rounded-xl border border-primary/50 bg-card p-6">
          <h3 className="mb-5 text-xl font-bold">{tituloSim}</h3>
          <ul className="flex flex-col gap-4">
            {sim.map((t, i) => (
              <li key={i} className="flex items-start gap-3">
                <span className="mt-0.5 flex size-6 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground">
                  <Check aria-label="Sim" className="size-4" strokeWidth={3} />
                </span>
                <span className="text-pretty">{t}</span>
              </li>
            ))}
          </ul>
        </div>
        <div className="rounded-xl border border-border bg-muted/40 p-6">
          <h3 className="mb-5 text-xl font-bold text-muted-foreground">{tituloNao}</h3>
          <ul className="flex flex-col gap-4">
            {nao.map((t, i) => (
              <li key={i} className="flex items-start gap-3">
                <span className="mt-0.5 flex size-6 shrink-0 items-center justify-center rounded-full border border-border bg-background text-muted-foreground">
                  <X aria-label="Não" className="size-4" strokeWidth={3} />
                </span>
                <span className="text-pretty text-muted-foreground">{t}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
}
export default EParaVoce;
