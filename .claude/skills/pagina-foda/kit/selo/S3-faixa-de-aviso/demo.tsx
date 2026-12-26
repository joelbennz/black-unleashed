import { FaixaAviso } from "./componente";
export default function Demo() {
  return (
    <div className="min-h-screen">
      <FaixaAviso texto="Últimas 12 vagas com bônus de lançamento." linkTexto="Garantir a minha" href="#" />
      <main className="mx-auto max-w-3xl space-y-6 px-6 py-16">
        <h1 className="text-3xl font-bold sm:text-5xl">Página de exemplo</h1>
        <p className="text-muted-foreground">A faixa fica no topo da página. O brilho passa a cada poucos segundos e o X fecha a faixa.</p>
        <div className="h-40 rounded-xl border border-border bg-card" />
      </main>
    </div>
  );
}
