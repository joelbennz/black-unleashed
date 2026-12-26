"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";

export type AbaDeslizante = {
  id: string;
  rotulo: string;
  /** conteúdo do painel (opcional). Sem conteúdo, o componente serve só como barra de abas. */
  conteudo?: React.ReactNode;
};

export type AbasDeslizantesProps = {
  abas: AbaDeslizante[];
  /** id da aba selecionada no início. Padrão: a primeira. */
  inicial?: string;
  onChange?: (id: string) => void;
  /** descrição da lista de abas para leitor de tela */
  rotulo?: string;
  className?: string;
};

/** M3 · abas deslizantes. Uma pílula desliza até a aba sob o mouse ou o foco e volta para a selecionada. */
export function AbasDeslizantes({ abas, inicial, onChange, rotulo = "Abas", className = "" }: AbasDeslizantesProps) {
  const [sel, setSel] = React.useState(inicial ?? abas[0]?.id);
  const [alvo, setAlvo] = React.useState<string | null>(null); // aba sob mouse/foco
  const [caixa, setCaixa] = React.useState<{ x: number; w: number } | null>(null);
  const refs = React.useRef<Record<string, HTMLButtonElement | null>>({});
  const reduzir = useReducedMotion();
  const base = React.useId();
  const destaque = alvo ?? sel;

  const medir = React.useCallback(() => {
    const b = destaque ? refs.current[destaque] : null;
    if (b) setCaixa({ x: b.offsetLeft, w: b.offsetWidth });
  }, [destaque]);

  React.useLayoutEffect(medir, [medir, abas.length]);
  React.useEffect(() => {
    window.addEventListener("resize", medir);
    return () => window.removeEventListener("resize", medir);
  }, [medir]);

  const escolher = (id: string) => { setSel(id); onChange?.(id); };

  const teclas = (e: React.KeyboardEvent, i: number) => {
    let j = -1;
    if (e.key === "ArrowRight") j = (i + 1) % abas.length;
    else if (e.key === "ArrowLeft") j = (i - 1 + abas.length) % abas.length;
    else if (e.key === "Home") j = 0;
    else if (e.key === "End") j = abas.length - 1;
    if (j < 0) return;
    e.preventDefault();
    refs.current[abas[j].id]?.focus();
  };

  const atual = abas.find((a) => a.id === sel);

  return (
    <div className={`min-w-0 max-w-full ${className}`}>
      <div
        role="tablist"
        aria-label={rotulo}
        onMouseLeave={() => setAlvo(null)}
        className="relative inline-flex max-w-full overflow-x-auto rounded-full border border-border bg-muted p-1 [scrollbar-width:none]"
      >
        <span
          aria-hidden
          className={`pointer-events-none absolute inset-y-1 left-0 rounded-full bg-primary ${reduzir ? "" : "transition-[transform,width] duration-300 ease-out"}`}
          style={{ width: caixa?.w ?? 0, transform: `translateX(${caixa?.x ?? 0}px)`, opacity: caixa ? 1 : 0 }}
        />
        {abas.map((a, i) => {
          const ativa = a.id === sel;
          const sobre = a.id === destaque;
          return (
            <button
              key={a.id}
              ref={(el) => { refs.current[a.id] = el; }}
              id={`${base}-aba-${a.id}`}
              role="tab"
              type="button"
              aria-selected={ativa}
              aria-controls={a.conteudo !== undefined ? `${base}-painel-${a.id}` : undefined}
              tabIndex={ativa ? 0 : -1}
              onClick={() => escolher(a.id)}
              onMouseEnter={() => setAlvo(a.id)}
              onFocus={() => setAlvo(a.id)}
              onBlur={() => setAlvo(null)}
              onKeyDown={(e) => teclas(e, i)}
              className={`relative z-10 shrink-0 whitespace-nowrap rounded-full px-4 py-2 text-sm font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring motion-reduce:transition-none ${
                sobre ? "text-primary-foreground" : ativa ? "text-foreground" : "text-muted-foreground"
              }`}
            >
              {a.rotulo}
            </button>
          );
        })}
      </div>

      {atual && atual.conteudo !== undefined && (
        <div id={`${base}-painel-${atual.id}`} role="tabpanel" aria-labelledby={`${base}-aba-${atual.id}`} tabIndex={0} className="mt-6 rounded-xl focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
          {atual.conteudo}
        </div>
      )}
    </div>
  );
}
export default AbasDeslizantes;
