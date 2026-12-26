"use client";
import * as React from "react";
import { DigitosQueDeslizam } from "./componente";

const precos = [297, 197, 1497, 97, 2490, 147];
const taxas = [12, 47, 83, 5, 100, 64];

export default function Demo() {
  const [i, setI] = React.useState(0);
  React.useEffect(() => {
    const t = setInterval(() => setI((x) => (x + 1) % precos.length), 1800);
    return () => clearInterval(t);
  }, []);
  const btn = "rounded-lg border border-border bg-card px-4 py-2 text-sm font-medium focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";
  return (
    <div className="mx-auto flex min-h-screen max-w-3xl flex-col items-center justify-center gap-12 px-4 py-16 text-center">
      <h1 className="text-balance text-3xl font-bold sm:text-4xl">O preço muda e os números acompanham</h1>
      <div className="grid w-full gap-6 sm:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-6">
          <p className="mb-2 text-sm text-muted-foreground">Investimento</p>
          <DigitosQueDeslizam valor={precos[i]} prefixo="R$" casas={2} className="text-5xl text-primary" />
        </div>
        <div className="rounded-xl border border-border bg-card p-6">
          <p className="mb-2 text-sm text-muted-foreground">Desconto de hoje</p>
          <DigitosQueDeslizam valor={taxas[i]} sufixo="%" className="text-5xl text-accent" />
        </div>
      </div>
      <div className="flex gap-3">
        <button type="button" className={btn} onClick={() => setI((x) => (x + 1) % precos.length)}>Próximo valor</button>
        <button type="button" className={btn} onClick={() => setI((x) => (x - 1 + precos.length) % precos.length)}>Valor anterior</button>
      </div>
    </div>
  );
}
