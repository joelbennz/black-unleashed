"use client";
import * as React from "react";

export type RodapeReveladoProps = {
  /** A página inteira (tudo que sobe e cobre o rodapé). */
  children: React.ReactNode;
  /** O rodapé em si (nó React). Fica fixo atrás da página. */
  rodape: React.ReactNode;
  /** Altura mínima do rodapé em px, usada se a medição falhar. Padrão 420. */
  alturaMinima?: number;
  className?: string;
};

/**
 * R3 · rodapé revelado. O rodapé fica fixo no fundo da tela, atrás da página;
 * ao fim da rolagem a página sobe e deixa o rodapé aparecer por baixo.
 * Com "reduzir movimento", vira rodapé comum, depois da página, sem nada fixo.
 */
export function RodapeRevelado({ children, rodape, alturaMinima = 420, className = "" }: RodapeReveladoProps) {
  const [reduzir, setReduzir] = React.useState(false);
  const [altura, setAltura] = React.useState(alturaMinima);
  const rodapeRef = React.useRef<HTMLDivElement>(null);

  React.useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    const ler = () => setReduzir(mq.matches);
    ler();
    mq.addEventListener("change", ler);
    return () => mq.removeEventListener("change", ler);
  }, []);

  React.useEffect(() => {
    const el = rodapeRef.current;
    if (!el || reduzir) return;
    const medir = () => setAltura(Math.max(alturaMinima, el.scrollHeight));
    medir();
    const ro = new ResizeObserver(medir);
    ro.observe(el);
    return () => ro.disconnect();
  }, [reduzir, alturaMinima, rodape]);

  if (reduzir) {
    return (
      <div className={className}>
        <div className="relative bg-background">{children}</div>
        <div>{rodape}</div>
      </div>
    );
  }

  return (
    <div className={`relative ${className}`}>
      {/* Página: fica por cima e deixa uma "janela" do tamanho do rodapé no fim. */}
      <div className="relative z-10 bg-background" style={{ marginBottom: altura }}>
        {children}
      </div>
      {/* Rodapé: fixo no fundo da tela, atrás da página. */}
      <div ref={rodapeRef} className="fixed inset-x-0 bottom-0 z-0 min-h-0 overflow-hidden" style={{ minHeight: alturaMinima }}>
        {rodape}
      </div>
    </div>
  );
}
export default RodapeRevelado;
