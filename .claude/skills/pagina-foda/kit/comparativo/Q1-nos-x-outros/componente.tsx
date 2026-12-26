import * as React from "react";
import { Check, X } from "lucide-react";

/** `true` = ✓, `false` = ✗, texto = mostra o texto. */
export type CelulaNosXOutros = boolean | string;
export type LinhaNosXOutros = { criterio: string; nos: CelulaNosXOutros; outros: CelulaNosXOutros };
export type NosXOutrosProps = {
  linhas: LinhaNosXOutros[];
  /** nome da coluna destacada (a nossa). */
  nomeNos: string;
  /** nome da outra coluna. */
  nomeOutros: string;
  /** título da coluna de critérios (pode ser vazio). */
  nomeCriterio?: string;
  /** legenda da tabela, para leitor de tela. */
  legenda?: string;
  className?: string;
};

function Celula({ v, destaque }: { v: CelulaNosXOutros; destaque?: boolean }) {
  if (typeof v === "string") return <span className={destaque ? "font-semibold" : "text-muted-foreground"}>{v}</span>;
  return v ? (
    <span className="inline-flex items-center justify-center">
      <span className={`flex size-7 items-center justify-center rounded-full ${destaque ? "bg-primary text-primary-foreground" : "bg-muted text-foreground"}`}>
        <Check aria-hidden className="size-4" strokeWidth={3} />
      </span>
      <span className="sr-only">Sim</span>
    </span>
  ) : (
    <span className="inline-flex items-center justify-center">
      <span className="flex size-7 items-center justify-center rounded-full bg-muted text-muted-foreground">
        <X aria-hidden className="size-4" strokeWidth={3} />
      </span>
      <span className="sr-only">Não</span>
    </span>
  );
}

/** Q1 · nós × outros. Tabela de duas colunas com ✓ e ✗; a coluna "nós" fica em destaque. */
export function NosXOutros({ linhas, nomeNos, nomeOutros, nomeCriterio = "", legenda, className = "" }: NosXOutrosProps) {
  return (
    <div className={`w-full ${className}`}>
      <table className="w-full table-fixed border-separate border-spacing-0 text-sm sm:text-base">
        {legenda ? <caption className="sr-only">{legenda}</caption> : null}
        <colgroup>
          <col className="w-[44%]" />
          <col className="w-[28%]" />
          <col className="w-[28%]" />
        </colgroup>
        <thead>
          <tr>
            <th scope="col" className="px-2 pb-3 text-left font-medium text-muted-foreground sm:px-4">{nomeCriterio || <span className="sr-only">Critério</span>}</th>
            <th scope="col" className="rounded-t-xl bg-primary px-2 py-4 text-center font-bold text-primary-foreground sm:px-4">{nomeNos}</th>
            <th scope="col" className="px-2 pb-3 text-center font-semibold text-muted-foreground sm:px-4">{nomeOutros}</th>
          </tr>
        </thead>
        <tbody>
          {linhas.map((l, i) => {
            const ultima = i === linhas.length - 1;
            return (
              <tr key={i}>
                <th scope="row" className="border-b border-border px-2 py-4 text-left font-medium sm:px-4">{l.criterio}</th>
                <td
                  className={`border-x border-b border-primary/40 bg-primary/10 px-2 py-4 text-center sm:px-4 ${ultima ? "rounded-b-xl" : ""}`}
                >
                  <Celula v={l.nos} destaque />
                </td>
                <td className="border-b border-border px-2 py-4 text-center sm:px-4"><Celula v={l.outros} /></td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
export default NosXOutros;
