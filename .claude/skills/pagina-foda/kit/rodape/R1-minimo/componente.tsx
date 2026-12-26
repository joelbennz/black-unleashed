import * as React from "react";

export type RodapeMinimoLink = { texto: string; href: string };
export type RodapeMinimoProps = {
  links: RodapeMinimoLink[];
  razao: string;
  cnpj: string;
  /** Ano mostrado. Se omitido, usa o ano atual. */
  ano?: number;
  className?: string;
};

/** R1 · mínimo. Uma linha de links, razão social, CNPJ e ano em fonte mono pequena. */
export function RodapeMinimo({ links, razao, cnpj, ano, className = "" }: RodapeMinimoProps) {
  const anoTexto = ano ?? new Date().getFullYear();
  return (
    <footer className={`border-t border-border bg-background px-6 py-8 font-mono text-xs text-muted-foreground ${className}`}>
      <div className="mx-auto flex max-w-6xl flex-col gap-4 md:flex-row md:items-center md:justify-between">
        <nav aria-label="Links do rodapé">
          <ul className="flex flex-wrap gap-x-5 gap-y-2">
            {links.map((l) => (
              <li key={l.href + l.texto}>
                <a
                  href={l.href}
                  className="rounded-md underline-offset-4 transition-colors hover:text-foreground hover:underline focus-visible:text-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
                >
                  {l.texto}
                </a>
              </li>
            ))}
          </ul>
        </nav>
        <p className="leading-relaxed">
          © {anoTexto} {razao} <span aria-hidden>·</span> CNPJ {cnpj}
        </p>
      </div>
    </footer>
  );
}
export default RodapeMinimo;
