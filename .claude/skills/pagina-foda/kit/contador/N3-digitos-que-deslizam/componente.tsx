"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";

export type DigitosQueDeslizamProps = {
  /** valor atual; ao mudar, cada dígito que mudou desliza até o novo. */
  valor: number;
  /** casas decimais mostradas. Padrão 0. */
  casas?: number;
  prefixo?: string;
  sufixo?: string;
  /** locale de formatação. Padrão "pt-BR". */
  locale?: string;
  /** duração do deslize em ms. Padrão 600. */
  duracao?: number;
  className?: string;
};

const DIGITOS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];

function Coluna({ d, duracao, parado }: { d: number; duracao: number; parado: boolean }) {
  return (
    <span aria-hidden className="relative inline-block h-[1.15em] w-[1ch] overflow-hidden align-bottom">
      <span
        className="block"
        style={{ transform: `translateY(${-d * 1.15}em)`, transition: parado ? "none" : `transform ${duracao}ms cubic-bezier(.2,.8,.2,1)` }}
      >
        {DIGITOS.map((n) => (
          <span key={n} className="block h-[1.15em] text-center leading-[1.15]">{n}</span>
        ))}
      </span>
    </span>
  );
}

/** N3 · dígitos que deslizam. Cada dígito rola para cima (sobe) ou para baixo (desce) quando o valor muda. */
export function DigitosQueDeslizam({ valor, casas = 0, prefixo, sufixo, locale = "pt-BR", duracao = 600, className = "" }: DigitosQueDeslizamProps) {
  const reduzir = useReducedMotion() ?? false;
  const texto = React.useMemo(
    () => new Intl.NumberFormat(locale, { minimumFractionDigits: casas, maximumFractionDigits: casas, useGrouping: true }).format(valor),
    [valor, casas, locale],
  );
  // Chave pela posição contada da direita: o dígito das unidades continua o mesmo elemento quando o número ganha uma casa.
  const chars = texto.split("");
  return (
    <span role="text" aria-label={`${prefixo ?? ""}${texto}${sufixo ?? ""}`} className={`inline-flex items-baseline font-bold tabular-nums ${className}`}>
      {prefixo ? <span aria-hidden className="mr-[0.15em]">{prefixo}</span> : null}
      <span aria-hidden className="inline-flex">
        {chars.map((c, i) => {
          const pos = chars.length - 1 - i;
          return /\d/.test(c) ? (
            <Coluna key={`d${pos}`} d={Number(c)} duracao={duracao} parado={reduzir} />
          ) : (
            <span key={`s${pos}`} className="inline-block h-[1.15em] leading-[1.15]">{c}</span>
          );
        })}
      </span>
      {sufixo ? <span aria-hidden className="ml-[0.15em]">{sufixo}</span> : null}
    </span>
  );
}
export default DigitosQueDeslizam;
