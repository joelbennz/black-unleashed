"use client";
import * as React from "react";
import { Check, X } from "lucide-react";

export type PlanoTabela = {
  nome: string;
  /** Preço já formatado (ex.: "R$ 99/mês"). Opcional. */
  preco?: string;
  recomendado?: boolean;
  cta?: { texto: string; href: string };
};
export type RecursoTabela = {
  nome: string;
  /** Um valor por plano, na mesma ordem: true = ✓, false = ✗, texto = o texto. */
  valores: (boolean | string)[];
};
export type TabelaDePlanosProps = {
  planos: PlanoTabela[];
  recursos: RecursoTabela[];
  /** Selo da coluna recomendada. Opcional. */
  seloRecomendado?: string;
  className?: string;
};

function Celula({ v }: { v: boolean | string }) {
  if (v === true) return (<><Check aria-hidden className="mx-auto size-5 text-accent" strokeWidth={3} /><span className="sr-only">Incluído</span></>);
  if (v === false) return (<><X aria-hidden className="mx-auto size-5 text-muted-foreground/60" /><span className="sr-only">Não incluído</span></>);
  return <span>{v}</span>;
}

const foco = "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

/** P4 · tabela de planos. Em telas largas é tabela; no celular vira abas, uma por plano. */
export function TabelaDePlanos({ planos, recursos, seloRecomendado, className = "" }: TabelaDePlanosProps) {
  const base = React.useId();
  const inicial = Math.max(0, planos.findIndex((p) => p.recomendado));
  const [ativo, setAtivo] = React.useState(inicial);

  const aoTeclar = (e: React.KeyboardEvent) => {
    let n = ativo;
    if (e.key === "ArrowRight") n = (ativo + 1) % planos.length;
    else if (e.key === "ArrowLeft") n = (ativo - 1 + planos.length) % planos.length;
    else if (e.key === "Home") n = 0;
    else if (e.key === "End") n = planos.length - 1;
    else return;
    e.preventDefault();
    setAtivo(n);
    document.getElementById(`${base}-aba-${n}`)?.focus();
  };

  const botao = (p: PlanoTabela) =>
    p.cta ? (
      <a
        href={p.cta.href}
        className={`mt-3 inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-semibold transition-[filter] ${foco} ${
          p.recomendado ? "bg-primary text-primary-foreground hover:brightness-90" : "border border-border hover:bg-muted"
        }`}
      >
        {p.cta.texto}
      </a>
    ) : null;

  return (
    <div className={`mx-auto w-full max-w-5xl px-4 ${className}`}>
      {/* Tabela: telas médias e maiores */}
      <div className="hidden md:block">
        <table className="w-full border-separate border-spacing-0 text-sm">
          <thead>
            <tr>
              <td />
              {planos.map((p) => (
                <th
                  key={p.nome}
                  scope="col"
                  className={`relative px-4 pb-5 pt-8 text-center align-bottom ${
                    p.recomendado ? "rounded-t-xl border-x border-t border-primary bg-card" : ""
                  }`}
                >
                  {p.recomendado && seloRecomendado ? (
                    <span className="absolute -top-3 left-1/2 -translate-x-1/2 whitespace-nowrap rounded-full bg-accent px-3 py-1 text-xs font-semibold text-accent-foreground">
                      {seloRecomendado}
                    </span>
                  ) : null}
                  <span className="block text-lg font-semibold">{p.nome}</span>
                  {p.preco ? <span className="mt-1 block text-2xl font-black">{p.preco}</span> : null}
                  {botao(p)}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {recursos.map((r, ri) => (
              <tr key={r.nome}>
                <th scope="row" className="border-t border-border px-4 py-4 text-left font-medium">{r.nome}</th>
                {planos.map((p, pi) => (
                  <td
                    key={p.nome}
                    className={`border-t px-4 py-4 text-center ${
                      p.recomendado
                        ? `border-x border-x-primary bg-card ${ri === recursos.length - 1 ? "rounded-b-xl border-b border-b-primary" : ""} border-t-border`
                        : "border-t-border"
                    }`}
                  >
                    <Celula v={r.valores[pi]} />
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Abas: celular */}
      <div className="md:hidden">
        <div role="tablist" aria-label="Planos" onKeyDown={aoTeclar} className="flex gap-1 rounded-lg border border-border bg-muted p-1">
          {planos.map((p, i) => (
            <button
              key={p.nome}
              id={`${base}-aba-${i}`}
              type="button"
              role="tab"
              aria-selected={ativo === i}
              aria-controls={`${base}-painel-${i}`}
              tabIndex={ativo === i ? 0 : -1}
              onClick={() => setAtivo(i)}
              className={`flex-1 rounded-md px-2 py-2 text-sm font-semibold transition-colors ${foco} ${
                ativo === i ? "bg-primary text-primary-foreground" : "text-muted-foreground"
              }`}
            >
              {p.nome}
            </button>
          ))}
        </div>
        {planos.map((p, i) => (
          <div
            key={p.nome}
            id={`${base}-painel-${i}`}
            role="tabpanel"
            aria-labelledby={`${base}-aba-${i}`}
            hidden={ativo !== i}
            className={`mt-4 rounded-xl border p-5 ${p.recomendado ? "border-primary" : "border-border"} bg-card`}
          >
            <div className="text-center">
              {p.recomendado && seloRecomendado ? (
                <span className="mb-2 inline-block rounded-full bg-accent px-3 py-1 text-xs font-semibold text-accent-foreground">{seloRecomendado}</span>
              ) : null}
              {p.preco ? <p className="text-3xl font-black">{p.preco}</p> : null}
              {botao(p)}
            </div>
            <ul className="mt-5 divide-y divide-border text-sm">
              {recursos.map((r) => (
                <li key={r.nome} className="flex items-center justify-between gap-4 py-3">
                  <span>{r.nome}</span>
                  <span className="shrink-0 text-right"><Celula v={r.valores[i]} /></span>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}
export default TabelaDePlanos;
