"use client";
import * as React from "react";

export type ContagemRegressivaProps = {
  /** Data real do fim. */
  ate: string | Date;
  /** Mostrado no lugar dos números quando a data já passou. */
  textoFinal: string;
  /** Rótulos das quatro caixas. */
  rotulos?: { dias: string; horas: string; minutos: string; segundos: string };
  /** Chamado uma vez quando zera. */
  onFim?: () => void;
  className?: string;
};

const ROTULOS = { dias: "Dias", horas: "Horas", minutos: "Min", segundos: "Seg" };

function restante(alvo: number, agora: number) {
  const ms = Math.max(0, alvo - agora);
  const s = Math.floor(ms / 1000);
  return { ms, dias: Math.floor(s / 86400), horas: Math.floor((s % 86400) / 3600), minutos: Math.floor((s % 3600) / 60), segundos: s % 60 };
}
const dois = (n: number) => String(n).padStart(2, "0");

/** N1 · contagem regressiva até uma data real. Ao zerar mostra `textoFinal`. */
export function ContagemRegressiva({ ate, textoFinal, rotulos = ROTULOS, onFim, className = "" }: ContagemRegressivaProps) {
  const alvo = React.useMemo(() => (ate instanceof Date ? ate.getTime() : new Date(ate).getTime()), [ate]);
  // null até montar: evita diferença entre servidor e navegador
  const [agora, setAgora] = React.useState<number | null>(null);
  const avisou = React.useRef(false);

  React.useEffect(() => {
    setAgora(Date.now());
    const t = setInterval(() => setAgora(Date.now()), 1000);
    return () => clearInterval(t);
  }, []);

  const invalida = Number.isNaN(alvo);
  const r = agora === null || invalida ? null : restante(alvo, agora);
  const fim = invalida || (r !== null && r.ms === 0);

  React.useEffect(() => {
    if (fim && !avisou.current && agora !== null) { avisou.current = true; onFim?.(); }
  }, [fim, agora, onFim]);

  if (fim) {
    return <p role="status" className={`inline-block rounded-lg border border-border bg-card px-5 py-3 text-lg font-semibold text-foreground ${className}`}>{textoFinal}</p>;
  }

  const caixas: [keyof typeof ROTULOS, number | null][] = [
    ["dias", r ? r.dias : null], ["horas", r ? r.horas : null], ["minutos", r ? r.minutos : null], ["segundos", r ? r.segundos : null],
  ];
  const falado = r ? `${r.dias} dias, ${r.horas} horas, ${r.minutos} minutos e ${r.segundos} segundos` : "";

  return (
    <div className={`inline-flex items-start gap-2 sm:gap-3 ${className}`} role="timer" aria-label={falado ? `Faltam ${falado}` : "Contagem regressiva"}>
      {caixas.map(([k, v], i) => (
        <React.Fragment key={k}>
          {i > 0 && <span aria-hidden className="pt-3 text-2xl font-bold text-muted-foreground sm:pt-4 sm:text-3xl">:</span>}
          <div aria-hidden className="flex min-w-14 flex-col items-center rounded-lg border border-border bg-card px-2 py-2 sm:min-w-20 sm:px-3 sm:py-3">
            <span className="text-2xl font-extrabold tabular-nums leading-none text-foreground sm:text-4xl">{v === null ? "--" : dois(v)}</span>
            <span className="mt-1 text-[10px] font-semibold uppercase tracking-wider text-muted-foreground sm:text-xs">{rotulos[k]}</span>
          </div>
        </React.Fragment>
      ))}
    </div>
  );
}
export default ContagemRegressiva;
