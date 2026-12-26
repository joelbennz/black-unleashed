"use client";
import * as React from "react";
import { Menu, X } from "lucide-react";

export type LinkPilula = { rotulo: string; href: string };

export type PilulaFlutuanteProps = {
  logo: React.ReactNode;
  logoHref?: string;
  links: LinkPilula[];
  cta?: { texto: string; href: string };
  /** distância de rolagem (px) para encolher. Padrão 40. */
  limite?: number;
  className?: string;
};

/** M2 · pílula flutuante. Menu em pílula centralizada que encolhe ao rolar; no celular abre em coluna. */
export function PilulaFlutuante({ logo, logoHref = "#", links, cta, limite = 40, className = "" }: PilulaFlutuanteProps) {
  const [encolhida, setEncolhida] = React.useState(false);
  const [aberto, setAberto] = React.useState(false);
  const botao = React.useRef<HTMLButtonElement>(null);
  const idPainel = React.useId();

  React.useEffect(() => {
    const f = () => setEncolhida(window.scrollY > limite);
    f();
    window.addEventListener("scroll", f, { passive: true });
    return () => window.removeEventListener("scroll", f);
  }, [limite]);

  React.useEffect(() => {
    if (!aberto) return;
    const f = (e: KeyboardEvent) => { if (e.key === "Escape") { setAberto(false); botao.current?.focus(); } };
    const g = () => { if (window.innerWidth >= 768) setAberto(false); };
    document.addEventListener("keydown", f);
    window.addEventListener("resize", g);
    return () => { document.removeEventListener("keydown", f); window.removeEventListener("resize", g); };
  }, [aberto]);

  return (
    <div className={`pointer-events-none fixed inset-x-0 top-3 z-50 flex justify-center px-3 ${className}`}>
      <nav
        aria-label="Principal"
        className={`pointer-events-auto w-full border border-border bg-background/80 shadow-lg backdrop-blur-lg transition-[max-width,padding] duration-500 motion-reduce:transition-none ${
          aberto ? "rounded-xl" : "rounded-full"
        } ${encolhida ? "max-w-2xl" : "max-w-5xl"}`}
      >
        <div className={`flex items-center justify-between gap-3 transition-[padding] duration-500 motion-reduce:transition-none ${encolhida ? "px-3 py-1.5" : "px-5 py-3"}`}>
          <a href={logoHref} className="flex items-center gap-2 rounded-full px-1 font-bold focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
            {logo}
          </a>

          <ul className="hidden items-center md:flex">
            {links.map((l, i) => (
              <li key={i}>
                <a href={l.href} className="rounded-full px-3 py-2 text-sm text-muted-foreground transition-colors hover:text-foreground focus-visible:text-foreground focus-visible:outline-2 focus-visible:outline-ring motion-reduce:transition-none">
                  {l.rotulo}
                </a>
              </li>
            ))}
          </ul>

          <div className="flex items-center gap-1">
            {cta && (
              <a href={cta.href} className="hidden rounded-full bg-primary px-4 py-2 text-sm font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring motion-reduce:transition-none sm:inline-flex">
                {cta.texto}
              </a>
            )}
            <button
              ref={botao}
              type="button"
              aria-label={aberto ? "Fechar menu" : "Abrir menu"}
              aria-expanded={aberto}
              aria-controls={idPainel}
              onClick={() => setAberto((v) => !v)}
              className="inline-flex size-10 items-center justify-center rounded-full hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring md:hidden"
            >
              {aberto ? <X aria-hidden className="size-5" /> : <Menu aria-hidden className="size-5" />}
            </button>
          </div>
        </div>

        <div id={idPainel} hidden={!aberto} className="md:hidden">
          <ul className="flex flex-col gap-1 border-t border-border px-3 py-3">
            {links.map((l, i) => (
              <li key={i}>
                <a href={l.href} onClick={() => setAberto(false)} className="block rounded-lg px-3 py-3 hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring">
                  {l.rotulo}
                </a>
              </li>
            ))}
            {cta && (
              <li className="pt-1">
                <a href={cta.href} onClick={() => setAberto(false)} className="flex justify-center rounded-full bg-primary px-5 py-3 font-semibold text-primary-foreground focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
                  {cta.texto}
                </a>
              </li>
            )}
          </ul>
        </div>
      </nav>
    </div>
  );
}
export default PilulaFlutuante;
