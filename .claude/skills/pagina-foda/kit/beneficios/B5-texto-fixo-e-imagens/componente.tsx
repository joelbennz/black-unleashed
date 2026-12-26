"use client";
import * as React from "react";
import Image from "next/image";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";

export type CenaFixa = { titulo: string; texto: string; imagem: string; alt: string };
export type TextoFixoImagensProps = { titulo?: string; cenas: CenaFixa[]; className?: string };

/** B5 · texto fixo e imagens passando. No desktop o texto fica preso à esquerda e muda conforme a imagem visível. No celular (ou "reduzir movimento") cada imagem vem com seu texto, em sequência. */
export function TextoFixoImagens({ titulo, cenas, className = "" }: TextoFixoImagensProps) {
  const reduzir = useReducedMotion();
  const [ativa, setAtiva] = React.useState(0);
  const [largo, setLargo] = React.useState(false);
  const itens = React.useRef<(HTMLElement | null)[]>([]);

  React.useEffect(() => {
    const m = window.matchMedia("(min-width: 1024px)");
    const f = () => setLargo(m.matches);
    f();
    m.addEventListener("change", f);
    return () => m.removeEventListener("change", f);
  }, []);

  const fixo = largo && !reduzir;

  React.useEffect(() => {
    if (!fixo) return;
    const io = new IntersectionObserver(
      (es) => {
        for (const e of es) if (e.isIntersecting) setAtiva(Number((e.target as HTMLElement).dataset.i));
      },
      { rootMargin: "-45% 0px -45% 0px" },
    );
    itens.current.forEach((el) => el && io.observe(el));
    return () => io.disconnect();
  }, [fixo, cenas.length]);

  const c = cenas[Math.min(ativa, cenas.length - 1)];

  return (
    <section className={`mx-auto w-full max-w-6xl px-4 sm:px-6 ${className}`}>
      <div className={fixo ? "grid grid-cols-2 gap-16" : ""}>
        {fixo && (
          <div className="sticky top-0 flex h-screen flex-col justify-center">
            {titulo && <h2 className="mb-8 text-balance text-4xl font-bold tracking-tight">{titulo}</h2>}
            <div aria-live="polite" className="min-h-48">
              <AnimatePresence mode="wait" initial={false}>
                <motion.div key={ativa} initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -12 }} transition={{ duration: 0.3 }}>
                  <p className="text-sm font-semibold uppercase tracking-widest text-primary">
                    {ativa + 1} / {cenas.length}
                  </p>
                  <h3 className="mt-3 text-3xl font-semibold tracking-tight">{c.titulo}</h3>
                  <p className="mt-4 max-w-md text-pretty text-lg text-muted-foreground">{c.texto}</p>
                </motion.div>
              </AnimatePresence>
            </div>
            <div className="mt-8 flex gap-2" aria-hidden>
              {cenas.map((_, i) => (
                <span key={i} className={`h-1.5 rounded-full transition-all duration-300 ${i === ativa ? "w-8 bg-primary" : "w-3 bg-border"}`} />
              ))}
            </div>
          </div>
        )}

        <div>
          {!fixo && titulo && <h2 className="mb-8 mt-16 text-balance text-3xl font-bold tracking-tight">{titulo}</h2>}
          <ol className="m-0 flex list-none flex-col p-0">
            {cenas.map((x, i) => (
              <li
                key={i}
                data-i={i}
                ref={(el) => { itens.current[i] = el; }}
                className={fixo ? "flex min-h-screen items-center" : "mb-12 last:mb-16"}
              >
                <figure className="m-0 w-full">
                  <div className="relative aspect-[4/3] w-full overflow-hidden rounded-xl border border-border bg-muted">
                    <Image src={x.imagem} alt={x.alt} fill sizes="(min-width: 1024px) 50vw, 100vw" className="object-cover" />
                  </div>
                  {!fixo && (
                    <figcaption className="mt-5">
                      <h3 className="text-xl font-semibold">{x.titulo}</h3>
                      <p className="mt-2 text-pretty text-muted-foreground">{x.texto}</p>
                    </figcaption>
                  )}
                </figure>
              </li>
            ))}
          </ol>
        </div>
      </div>
    </section>
  );
}
export default TextoFixoImagens;
