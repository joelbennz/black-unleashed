"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";
import { Check } from "lucide-react";

export type PlanoSeletor = {
  nome: string;
  /** Preço por mês no ciclo mensal (número). */
  mensal: number;
  /** Preço por mês no ciclo anual (número, já com desconto). */
  anual: number;
  itens: string[];
  destaque?: boolean;
  /** Botão do cartão. Se omitido, usa o botão padrão de `cta`. */
  cta?: { texto: string; href: string };
};

export type PlanosComSeletorProps = {
  planos: PlanoSeletor[];
  /** Botão usado nos planos que não definem o seu. */
  cta: { texto: string; href: string };
  rotuloMensal: string;
  rotuloAnual: string;
  /** Texto pequeno ao lado do "anual" (ex.: economia). Opcional. */
  notaAnual?: string;
  /** Texto do selo do plano em destaque. Opcional. */
  seloDestaque?: string;
  /** Prefixo do preço. Padrão "R$". */
  moeda?: string;
  /** Texto após o preço. Padrão "/mês". */
  periodo?: string;
  className?: string;
};

function useContagem(alvo: number, reduzir: boolean) {
  const [valor, setValor] = React.useState(alvo);
  const atual = React.useRef(alvo);
  React.useEffect(() => {
    if (reduzir) {
      atual.current = alvo;
      setValor(alvo);
      return;
    }
    const de = atual.current;
    const t0 = performance.now();
    let raf = 0;
    const passo = (t: number) => {
      const p = Math.min(1, (t - t0) / 450);
      const e = 1 - Math.pow(1 - p, 3);
      const v = de + (alvo - de) * e;
      atual.current = v;
      setValor(v);
      if (p < 1) raf = requestAnimationFrame(passo);
    };
    raf = requestAnimationFrame(passo);
    return () => cancelAnimationFrame(raf);
  }, [alvo, reduzir]);
  return valor;
}

function Preco({ alvo, moeda, periodo, reduzir }: { alvo: number; moeda: string; periodo: string; reduzir: boolean }) {
  const v = useContagem(alvo, reduzir);
  const texto = Math.round(v).toLocaleString("pt-BR");
  return (
    <p className="mt-4 flex items-baseline gap-1">
      <span aria-hidden className="text-lg text-muted-foreground">{moeda}</span>
      <span aria-hidden className="text-5xl font-black tracking-tight tabular-nums">{texto}</span>
      <span aria-hidden className="text-sm text-muted-foreground">{periodo}</span>
      <span className="sr-only">{`${moeda} ${alvo.toLocaleString("pt-BR")} ${periodo}`}</span>
    </p>
  );
}

/** P2 · planos com seletor mensal/anual. Os preços trocam com uma contagem curta. */
export function PlanosComSeletor({
  planos, cta, rotuloMensal, rotuloAnual, notaAnual, seloDestaque, moeda = "R$", periodo = "/mês", className = "",
}: PlanosComSeletorProps) {
  const reduzir = !!useReducedMotion();
  const [anual, setAnual] = React.useState(false);
  const opcoes = [
    { id: false, rotulo: rotuloMensal },
    { id: true, rotulo: rotuloAnual },
  ];
  return (
    <div className={`mx-auto w-full max-w-6xl px-4 ${className}`}>
      <div className="flex flex-col items-center gap-2">
        <div role="radiogroup" aria-label={`${rotuloMensal} ou ${rotuloAnual}`} className="inline-flex rounded-full border border-border bg-muted p-1">
          {opcoes.map((o) => (
            <button
              key={String(o.id)}
              type="button"
              role="radio"
              aria-checked={anual === o.id}
              onClick={() => setAnual(o.id)}
              className={`rounded-full px-5 py-2 text-sm font-semibold transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring ${
                anual === o.id ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground"
              }`}
            >
              {o.rotulo}
            </button>
          ))}
        </div>
        {notaAnual ? <p className="text-xs text-accent">{notaAnual}</p> : null}
      </div>

      <ul className="mt-10 grid items-stretch gap-6 md:grid-cols-[repeat(auto-fit,minmax(0,1fr))]">
        {planos.map((p) => {
          const c = p.cta ?? cta;
          return (
            <li
              key={p.nome}
              className={`relative flex flex-col rounded-xl border p-7 ${
                p.destaque ? "border-primary bg-card shadow-[0_0_60px_-20px_var(--primary)] md:-my-3 md:py-10" : "border-border bg-card"
              }`}
            >
              {p.destaque && seloDestaque ? (
                <span className="absolute -top-3 left-1/2 -translate-x-1/2 whitespace-nowrap rounded-full bg-accent px-3 py-1 text-xs font-semibold text-accent-foreground">
                  {seloDestaque}
                </span>
              ) : null}
              <h3 className="text-lg font-semibold">{p.nome}</h3>
              <Preco alvo={anual ? p.anual : p.mensal} moeda={moeda} periodo={periodo} reduzir={reduzir} />
              <ul className="mt-6 flex-1 space-y-3">
                {p.itens.map((i) => (
                  <li key={i} className="flex items-start gap-2 text-sm">
                    <Check aria-hidden className="mt-0.5 size-4 shrink-0 text-accent" strokeWidth={3} />
                    <span>{i}</span>
                  </li>
                ))}
              </ul>
              <a
                href={c.href}
                className={`mt-8 flex items-center justify-center rounded-lg px-5 py-3 text-sm font-semibold transition-[filter] focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring ${
                  p.destaque ? "bg-primary text-primary-foreground hover:brightness-90" : "border border-border hover:bg-muted"
                }`}
              >
                {c.texto}
              </a>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
export default PlanosComSeletor;
