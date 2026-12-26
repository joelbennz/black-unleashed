"use client";
import * as React from "react";
import { Menu, X } from "lucide-react";

export type LinkMenu = { rotulo: string; href: string };

export type CabecalhoFixoProps = {
  /** marca: texto ou imagem (qualquer conteúdo React) */
  logo: React.ReactNode;
  logoHref?: string;
  links: LinkMenu[];
  cta?: { texto: string; href: string };
  /** distância de rolagem (px) para ganhar o fundo desfocado. Padrão 8. */
  limite?: number;
  className?: string;
};

/** M1 · cabeçalho fixo. Logo, links e botão; fundo desfocado ao rolar; hambúrguer abre painel no celular. */
export function CabecalhoFixo({ logo, logoHref = "#", links, cta, limite = 8, className = "" }: CabecalhoFixoProps) {
  const [rolou, setRolou] = React.useState(false);
  const [aberto, setAberto] = React.useState(false);
  const botao = React.useRef<HTMLButtonElement>(null);
  const idPainel = React.useId();

  React.useEffect(() => {
    const f = () => setRolou(window.scrollY > limite);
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

  const fundo = rolou || aberto;
  return (
    <header
      className={`fixed inset-x-0 top-0 z-50 border-b transition-[background-color,border-color,backdrop-filter] duration-300 motion-reduce:transition-none ${
        fundo ? "border-border bg-background/75 backdrop-blur-lg" : "border-transparent bg-transparent"
      } ${className}`}
    >
      <nav aria-label="Principal" className="mx-auto flex h-16 max-w-6xl items-center justify-between gap-4 px-4">
        <a href={logoHref} className="flex items-center gap-2 rounded-md text-lg font-bold focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
          {logo}
        </a>

        <ul className="hidden items-center gap-1 md:flex">
          {links.map((l, i) => (
            <li key={i}>
              <a href={l.href} className="rounded-md px-3 py-2 text-sm text-muted-foreground transition-colors hover:text-foreground focus-visible:text-foreground focus-visible:outline-2 focus-visible:outline-ring motion-reduce:transition-none">
                {l.rotulo}
              </a>
            </li>
          ))}
        </ul>

        <div className="flex items-center gap-2">
          {cta && (
            <a href={cta.href} className="hidden rounded-full bg-primary px-5 py-2.5 text-sm font-semibold text-primary-foreground transition-[filter] hover:brightness-90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring motion-reduce:transition-none sm:inline-flex">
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
            className="inline-flex size-11 items-center justify-center rounded-md hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring md:hidden"
          >
            {aberto ? <X aria-hidden className="size-6" /> : <Menu aria-hidden className="size-6" />}
          </button>
        </div>
      </nav>

      <div id={idPainel} hidden={!aberto} className="border-t border-border bg-background/95 backdrop-blur-lg md:hidden">
        <ul className="mx-auto flex max-w-6xl flex-col gap-1 px-4 py-4">
          {links.map((l, i) => (
            <li key={i}>
              <a href={l.href} onClick={() => setAberto(false)} className="block rounded-md px-3 py-3 text-base hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring">
                {l.rotulo}
              </a>
            </li>
          ))}
          {cta && (
            <li className="pt-2">
              <a href={cta.href} onClick={() => setAberto(false)} className="flex justify-center rounded-full bg-primary px-5 py-3 text-base font-semibold text-primary-foreground focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
                {cta.texto}
              </a>
            </li>
          )}
        </ul>
      </div>
    </header>
  );
}
export default CabecalhoFixo;
