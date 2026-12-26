"use client";
import * as React from "react";
import Image from "next/image";
import { ChevronLeft, ChevronRight } from "lucide-react";

export type Perfil = {
  foto: string;
  nome: string;
  /** Resultado em destaque (ex.: "+120 clientes em 3 meses"). */
  resultado: string;
  frase: string;
};
export type CarrosselDePerfisProps = {
  perfis: Perfil[];
  className?: string;
};

const foco = "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

/** D5 · carrossel de perfis. Arraste (dedo ou mouse) ou use as setas. */
export function CarrosselDePerfis({ perfis, className = "" }: CarrosselDePerfisProps) {
  const trilho = React.useRef<HTMLDivElement>(null);
  const [fim, setFim] = React.useState({ ini: true, fim: false });
  const arrasto = React.useRef<{ x: number; sl: number; ativo: boolean; moveu: boolean } | null>(null);
  const [arrastando, setArrastando] = React.useState(false);

  const atualizar = React.useCallback(() => {
    const el = trilho.current;
    if (!el) return;
    setFim({ ini: el.scrollLeft < 4, fim: el.scrollLeft + el.clientWidth >= el.scrollWidth - 4 });
  }, []);
  React.useEffect(() => {
    atualizar();
    const el = trilho.current;
    if (!el) return;
    const ro = new ResizeObserver(atualizar);
    ro.observe(el);
    return () => ro.disconnect();
  }, [atualizar]);

  const passo = (dir: number) => {
    const el = trilho.current;
    if (!el) return;
    const card = el.querySelector<HTMLElement>("[data-perfil]");
    const larg = (card?.offsetWidth ?? 280) + 16;
    el.scrollBy({ left: dir * larg, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  };

  // Arrastar com o mouse (o toque já rola nativamente).
  const aoApertar = (e: React.PointerEvent<HTMLDivElement>) => {
    if (e.pointerType !== "mouse" || e.button !== 0) return;
    arrasto.current = { x: e.clientX, sl: trilho.current!.scrollLeft, ativo: true, moveu: false };
  };
  const aoMover = (e: React.PointerEvent<HTMLDivElement>) => {
    const a = arrasto.current;
    if (!a?.ativo) return;
    const dx = e.clientX - a.x;
    if (!a.moveu && Math.abs(dx) > 4) { a.moveu = true; setArrastando(true); }
    if (a.moveu) trilho.current!.scrollLeft = a.sl - dx;
  };
  const soltar = () => {
    const a = arrasto.current;
    arrasto.current = null;
    if (a?.moveu) {
      setArrastando(false);
      const el = trilho.current!;
      const card = el.querySelector<HTMLElement>("[data-perfil]");
      const larg = (card?.offsetWidth ?? 280) + 16;
      el.scrollTo({ left: Math.round(el.scrollLeft / larg) * larg, behavior: "smooth" });
    }
  };

  return (
    <section aria-roledescription="carrossel" aria-label="Depoimentos" className={`mx-auto w-full max-w-6xl ${className}`}>
      <div
        ref={trilho}
        onScroll={atualizar}
        onPointerDown={aoApertar}
        onPointerMove={aoMover}
        onPointerUp={soltar}
        onPointerLeave={soltar}
        onDragStart={(e) => e.preventDefault()}
        tabIndex={0}
        role="group"
        aria-label="Lista de perfis"
        className={`flex gap-4 overflow-x-auto px-4 pb-4 [scrollbar-width:none] [&::-webkit-scrollbar]:hidden ${arrastando ? "cursor-grabbing select-none" : "cursor-grab snap-x snap-mandatory"} ${foco}`}
      >
        {perfis.map((p, i) => (
          <article
            key={p.nome + i}
            data-perfil
            className="flex w-[78%] shrink-0 snap-start flex-col items-center rounded-xl border border-border bg-card p-6 text-center sm:w-72"
          >
            <span className="relative size-20 overflow-hidden rounded-full bg-muted ring-2 ring-primary">
              <Image src={p.foto} alt={`Foto de ${p.nome}`} fill sizes="80px" className="object-cover" draggable={false} />
            </span>
            <h3 className="mt-4 font-semibold">{p.nome}</h3>
            <p className="mt-1 rounded-full bg-accent px-3 py-1 text-xs font-semibold text-accent-foreground">{p.resultado}</p>
            <p className="mt-4 text-sm leading-relaxed text-muted-foreground">“{p.frase}”</p>
          </article>
        ))}
      </div>
      <div className="mt-4 flex justify-center gap-3">
        <button type="button" onClick={() => passo(-1)} disabled={fim.ini} aria-label="Anterior" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted disabled:opacity-40 disabled:hover:bg-transparent ${foco}`}>
          <ChevronLeft aria-hidden className="size-5" />
        </button>
        <button type="button" onClick={() => passo(1)} disabled={fim.fim} aria-label="Próximo" className={`flex size-11 items-center justify-center rounded-full border border-border hover:bg-muted disabled:opacity-40 disabled:hover:bg-transparent ${foco}`}>
          <ChevronRight aria-hidden className="size-5" />
        </button>
      </div>
    </section>
  );
}
export default CarrosselDePerfis;
