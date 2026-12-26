"use client";
import * as React from "react";
import Image from "next/image";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";
import { ChevronDown } from "lucide-react";

export type AbaComImagem = { rotulo: string; titulo: string; texto: string; imagem: string; alt: string };
export type AbasComImagemProps = {
  titulo?: string;
  subtitulo?: string;
  abas: AbaComImagem[];
  /** índice da aba aberta no início. Padrão 0. */
  inicial?: number;
  className?: string;
};

function useDesktop() {
  const [d, setD] = React.useState(false);
  React.useEffect(() => {
    const m = window.matchMedia("(min-width: 768px)");
    const f = () => setD(m.matches);
    f();
    m.addEventListener("change", f);
    return () => m.removeEventListener("change", f);
  }, []);
  return d;
}

/** B4 · abas com imagem. Desktop: abas no topo, imagem e texto trocam com fade. Celular: sanfona. */
export function AbasComImagem({ titulo, subtitulo, abas, inicial = 0, className = "" }: AbasComImagemProps) {
  const id = React.useId();
  const reduzir = useReducedMotion();
  const desktop = useDesktop();
  const [ativa, setAtiva] = React.useState(inicial);
  const refs = React.useRef<(HTMLButtonElement | null)[]>([]);

  const onKey = (e: React.KeyboardEvent) => {
    const n = abas.length;
    let j = -1;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") j = (ativa + 1) % n;
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") j = (ativa - 1 + n) % n;
    else if (e.key === "Home") j = 0;
    else if (e.key === "End") j = n - 1;
    if (j >= 0) { e.preventDefault(); setAtiva(j); refs.current[j]?.focus(); }
  };

  const conteudo = (a: AbaComImagem) => (
    <div className="grid items-center gap-6 md:grid-cols-2 md:gap-10">
      <div className="relative aspect-[4/3] w-full overflow-hidden rounded-xl border border-border bg-muted">
        <Image src={a.imagem} alt={a.alt} fill sizes="(min-width: 768px) 50vw, 100vw" className="object-cover" />
      </div>
      <div>
        <h3 className="text-2xl font-semibold tracking-tight">{a.titulo}</h3>
        <p className="mt-3 text-pretty text-muted-foreground">{a.texto}</p>
      </div>
    </div>
  );

  const anim = reduzir
    ? { initial: false as const, animate: { opacity: 1 }, exit: { opacity: 1 }, transition: { duration: 0 } }
    : { initial: { opacity: 0, y: 8 }, animate: { opacity: 1, y: 0 }, exit: { opacity: 0 }, transition: { duration: 0.25 } };

  return (
    <section className={`mx-auto w-full max-w-5xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-10 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}

      {desktop ? (
        <div>
          <div role="tablist" aria-label={titulo ?? "Benefícios"} onKeyDown={onKey} className="mb-8 flex flex-wrap justify-center gap-2">
            {abas.map((a, i) => (
              <button
                key={i}
                ref={(el) => { refs.current[i] = el; }}
                role="tab"
                id={`${id}-t${i}`}
                aria-selected={ativa === i}
                aria-controls={`${id}-p${i}`}
                tabIndex={ativa === i ? 0 : -1}
                onClick={() => setAtiva(i)}
                className={`rounded-full border px-5 py-2.5 text-sm font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring ${
                  ativa === i ? "border-primary bg-primary text-primary-foreground" : "border-border bg-card text-muted-foreground hover:text-foreground"
                }`}
              >
                {a.rotulo}
              </button>
            ))}
          </div>
          <div className="min-h-[22rem]">
            <AnimatePresence mode="wait" initial={false}>
              <motion.div key={ativa} role="tabpanel" id={`${id}-p${ativa}`} aria-labelledby={`${id}-t${ativa}`} tabIndex={0} className="focus-visible:outline-2 focus-visible:outline-ring" {...anim}>
                {conteudo(abas[ativa])}
              </motion.div>
            </AnimatePresence>
          </div>
        </div>
      ) : (
        <div className="flex flex-col gap-3">
          {abas.map((a, i) => {
            const aberta = ativa === i;
            return (
              <div key={i} className="overflow-hidden rounded-xl border border-border bg-card">
                <h3 className="m-0">
                  <button
                    id={`${id}-t${i}`}
                    aria-expanded={aberta}
                    aria-controls={`${id}-p${i}`}
                    onClick={() => setAtiva(aberta ? -1 : i)}
                    className="flex w-full items-center justify-between gap-3 px-4 py-4 text-left font-medium focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring"
                  >
                    {a.rotulo}
                    <ChevronDown aria-hidden className={`size-5 shrink-0 transition-transform duration-300 motion-reduce:transition-none ${aberta ? "rotate-180" : ""}`} />
                  </button>
                </h3>
                <div className={`grid transition-[grid-template-rows] duration-300 motion-reduce:transition-none ${aberta ? "grid-rows-[1fr]" : "grid-rows-[0fr]"}`}>
                  <div id={`${id}-p${i}`} role="region" aria-labelledby={`${id}-t${i}`} className="min-h-0 overflow-hidden" inert={!aberta}>
                    <div className="px-4 pb-5">{conteudo(a)}</div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </section>
  );
}
export default AbasComImagem;
