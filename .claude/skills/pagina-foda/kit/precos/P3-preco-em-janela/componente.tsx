"use client";
import * as React from "react";
import { Check, X } from "lucide-react";

export type PrecoEmJanelaPlano = {
  nome: string;
  de?: string;
  por: string;
  parcelas?: string;
  itens: string[];
  cta: { texto: string; href: string };
  garantia?: string;
};

export type PrecoEmJanelaProps = {
  /** Texto do botão que abre a janela. */
  textoBotao: string;
  plano: PrecoEmJanelaPlano;
  className?: string;
};

/** P3 · preço em janela. O botão abre um <dialog> modal: foco preso, Esc e clique fora fecham. */
export function PrecoEmJanela({ textoBotao, plano, className = "" }: PrecoEmJanelaProps) {
  const ref = React.useRef<HTMLDialogElement>(null);
  const titulo = React.useId();

  const abrir = () => {
    const d = ref.current;
    if (!d || d.open) return;
    d.showModal();
    document.body.style.overflow = "hidden";
  };
  const fechar = () => ref.current?.close();

  // Ao fechar por qualquer caminho (Esc, botão, clique fora), solta a rolagem.
  React.useEffect(() => {
    const d = ref.current;
    if (!d) return;
    const aoFechar = () => { document.body.style.overflow = ""; };
    d.addEventListener("close", aoFechar);
    return () => { d.removeEventListener("close", aoFechar); document.body.style.overflow = ""; };
  }, []);

  return (
    <>
      <button
        type="button"
        onClick={abrir}
        aria-haspopup="dialog"
        className={`inline-flex items-center rounded-full bg-primary px-7 py-4 text-base font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring ${className}`}
      >
        {textoBotao}
      </button>
      <dialog
        ref={ref}
        aria-labelledby={titulo}
        onClick={(e) => { if (e.target === ref.current) fechar(); }}
        className="m-auto w-[calc(100%-2rem)] max-w-md rounded-xl border border-border bg-card p-0 text-card-foreground backdrop:bg-background/70 backdrop:backdrop-blur-sm"
      >
        <div className="relative max-h-[90vh] overflow-y-auto p-7">
          <button
            type="button"
            onClick={fechar}
            aria-label="Fechar"
            className="absolute right-4 top-4 rounded-md p-2 text-muted-foreground hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
          >
            <X aria-hidden className="size-5" />
          </button>
          <h3 id={titulo} className="pr-8 text-2xl font-bold">{plano.nome}</h3>
          <div className="mt-4">
            {plano.de ? <p className="text-sm text-muted-foreground"><s>{plano.de}</s></p> : null}
            <p className="text-4xl font-black tracking-tight">{plano.por}</p>
            {plano.parcelas ? <p className="mt-1 text-sm text-muted-foreground">{plano.parcelas}</p> : null}
          </div>
          <ul className="mt-6 space-y-3">
            {plano.itens.map((i) => (
              <li key={i} className="flex items-start gap-3 text-sm">
                <Check aria-hidden className="mt-0.5 size-4 shrink-0 text-accent" strokeWidth={3} />
                <span>{i}</span>
              </li>
            ))}
          </ul>
          <a
            href={plano.cta.href}
            className="mt-7 flex w-full items-center justify-center rounded-lg bg-primary px-6 py-4 font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            {plano.cta.texto}
          </a>
          {plano.garantia ? <p className="mt-4 text-center text-xs text-muted-foreground">{plano.garantia}</p> : null}
        </div>
      </dialog>
    </>
  );
}
export default PrecoEmJanela;
