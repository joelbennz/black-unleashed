"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";

export type AnelDeProgressoProps = {
  /** porcentagem de 0 a 100. Use esta OU `ocupadas` + `total`. */
  porcentagem?: number;
  /** vagas já preenchidas (reais). */
  ocupadas?: number;
  /** total de vagas. */
  total?: number;
  /** texto pequeno sob o número, dentro do anel. */
  legenda?: string;
  /** descrição para leitor de tela. Ex.: "Vagas preenchidas". */
  rotulo?: string;
  /** diâmetro em px. Padrão 160. */
  tamanho?: number;
  /** espessura do traço em px. Padrão 12. */
  espessura?: number;
  /** duração do preenchimento em ms. Padrão 1400. */
  duracao?: number;
  className?: string;
};

/** N4 · anel de progresso. Preenche até a porcentagem quando entra na tela (uma vez). Para vagas reais. */
export function AnelDeProgresso({
  porcentagem, ocupadas, total, legenda, rotulo = "Progresso", tamanho = 160, espessura = 12, duracao = 1400, className = "",
}: AnelDeProgressoProps) {
  const reduzir = useReducedMotion() ?? false;
  const alvo = Math.round(
    Math.min(100, Math.max(0, porcentagem ?? (total && total > 0 ? ((ocupadas ?? 0) / total) * 100 : 0))),
  );
  const ref = React.useRef<HTMLDivElement>(null);
  const [atual, setAtual] = React.useState(reduzir ? alvo : 0);
  const [visto, setVisto] = React.useState(false);

  React.useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver === "undefined") { setVisto(true); return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { setVisto(true); io.disconnect(); } }, { threshold: 0.4 });
    io.observe(el);
    return () => io.disconnect();
  }, []);

  React.useEffect(() => {
    if (!visto) return;
    if (reduzir || duracao <= 0) { setAtual(alvo); return; }
    let raf = 0;
    const t0 = performance.now();
    const passo = (t: number) => {
      const p = Math.min(1, (t - t0) / duracao);
      setAtual(Math.round((1 - Math.pow(1 - p, 3)) * alvo));
      if (p < 1) raf = requestAnimationFrame(passo);
    };
    raf = requestAnimationFrame(passo);
    return () => cancelAnimationFrame(raf);
  }, [visto, alvo, reduzir, duracao]);

  const r = (tamanho - espessura) / 2;
  const c = 2 * Math.PI * r;
  const preenchido = visto || reduzir ? alvo : 0;

  return (
    <div
      ref={ref}
      role="progressbar"
      aria-label={rotulo}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-valuenow={alvo}
      aria-valuetext={total != null && ocupadas != null ? `${ocupadas} de ${total}, ${alvo}%` : `${alvo}%`}
      style={{ width: tamanho, height: tamanho }}
      className={`relative inline-flex max-w-full shrink-0 items-center justify-center ${className}`}
    >
      <svg aria-hidden width={tamanho} height={tamanho} viewBox={`0 0 ${tamanho} ${tamanho}`} className="absolute inset-0 -rotate-90">
        <circle cx={tamanho / 2} cy={tamanho / 2} r={r} fill="none" strokeWidth={espessura} className="stroke-muted" />
        <circle
          cx={tamanho / 2} cy={tamanho / 2} r={r} fill="none" strokeWidth={espessura} strokeLinecap="round"
          className="stroke-primary"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - preenchido / 100)}
          style={{
            transition: reduzir ? "none" : `stroke-dashoffset ${duracao}ms cubic-bezier(.2,.8,.2,1)`,
            filter: "drop-shadow(0 0 6px color-mix(in oklab, var(--primary) 50%, transparent))",
          }}
        />
      </svg>
      <div className="relative text-center">
        <div aria-hidden className="font-bold tabular-nums leading-none" style={{ fontSize: tamanho * 0.26 }}>
          {atual}<span style={{ fontSize: tamanho * 0.14 }}>%</span>
        </div>
        {legenda ? <div aria-hidden className="mt-1 px-2 text-muted-foreground" style={{ fontSize: Math.max(11, tamanho * 0.085) }}>{legenda}</div> : null}
      </div>
    </div>
  );
}
export default AnelDeProgresso;
