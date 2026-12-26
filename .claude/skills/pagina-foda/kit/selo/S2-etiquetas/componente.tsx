import * as React from "react";

export type EtiquetaTom = "primary" | "accent" | "muted";
export type EtiquetaProps = {
  texto: string;
  /** Ícone opcional (ex.: um ícone do lucide-react). */
  icone?: React.ReactNode;
  tom?: EtiquetaTom;
  className?: string;
};

const tons: Record<EtiquetaTom, string> = {
  primary: "bg-gradient-to-r from-primary to-primary/60 text-primary-foreground",
  accent: "bg-gradient-to-r from-accent to-accent/60 text-accent-foreground",
  muted: "bg-gradient-to-r from-muted to-card text-foreground border border-border",
};

/** S2 · etiqueta em pílula com degradê e ícone opcional. */
export function Etiqueta({ texto, icone, tom = "primary", className = "" }: EtiquetaProps) {
  return (
    <span className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-bold uppercase tracking-wide shadow-sm ${tons[tom]} ${className}`}>
      {icone && <span aria-hidden className="inline-flex size-3.5 items-center justify-center [&>svg]:size-3.5">{icone}</span>}
      {texto}
    </span>
  );
}

export type EtiquetasProps = {
  itens: { texto: string; icone?: React.ReactNode; tom?: EtiquetaTom }[];
  className?: string;
};

/** Grupo de etiquetas que quebra linha. */
export function Etiquetas({ itens, className = "" }: EtiquetasProps) {
  return (
    <ul className={`flex flex-wrap gap-2 ${className}`}>
      {itens.map((it, i) => (
        <li key={i}><Etiqueta {...it} /></li>
      ))}
    </ul>
  );
}
export default Etiquetas;
