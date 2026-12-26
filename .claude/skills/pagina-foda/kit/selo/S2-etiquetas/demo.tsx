import { Flame, Sparkles, Star, Zap } from "lucide-react";
import { Etiqueta, Etiquetas } from "./componente";
export default function Demo() {
  return (
    <main className="mx-auto min-h-screen max-w-3xl space-y-10 px-6 py-16">
      <h1 className="text-3xl font-bold sm:text-4xl">Etiquetas</h1>
      <Etiquetas
        itens={[
          { texto: "Mais vendido", icone: <Flame /> },
          { texto: "Novo", icone: <Sparkles />, tom: "accent" },
          { texto: "Recomendado", icone: <Star />, tom: "muted" },
          { texto: "Últimas vagas", icone: <Zap /> },
          { texto: "Sem ícone", tom: "accent" },
        ]}
      />
      <article className="rounded-xl border border-border bg-card p-6">
        <Etiqueta texto="Mais vendido" icone={<Flame />} />
        <h2 className="mt-3 text-xl font-semibold">Plano completo</h2>
        <p className="text-muted-foreground">A etiqueta também funciona solta, em cima de um cartão.</p>
      </article>
    </main>
  );
}
