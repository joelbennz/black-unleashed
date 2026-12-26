import * as React from "react";

export type NomeGiganteLink = { texto: string; href: string };
export type NomeGiganteProps = {
  marca: string;
  links: NomeGiganteLink[];
  className?: string;
};

/** R2 · nome gigante. O nome da marca ocupa a largura toda e é cortado pela borda de baixo. */
export function NomeGigante({ marca, links, className = "" }: NomeGiganteProps) {
  return (
    <footer className={`relative overflow-hidden border-t border-border bg-background pt-12 ${className}`}>
      <nav aria-label="Links do rodapé" className="mx-auto max-w-6xl px-6">
        <ul className="flex flex-wrap gap-x-8 gap-y-3 text-sm">
          {links.map((l) => (
            <li key={l.href + l.texto}>
              <a
                href={l.href}
                className="rounded-md text-muted-foreground transition-colors hover:text-foreground focus-visible:text-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
              >
                {l.texto}
              </a>
            </li>
          ))}
        </ul>
      </nav>
      <p
        aria-label={marca}
        className="mt-10 select-none whitespace-nowrap bg-gradient-to-b from-foreground/90 to-foreground/10 bg-clip-text text-center font-black uppercase leading-[0.78] tracking-tighter text-transparent"
        style={{ fontSize: "clamp(3.5rem, 22.5vw, 30rem)", transform: "translateY(12%)" }}
      >
        <span aria-hidden>{marca}</span>
      </p>
    </footer>
  );
}
export default NomeGigante;
