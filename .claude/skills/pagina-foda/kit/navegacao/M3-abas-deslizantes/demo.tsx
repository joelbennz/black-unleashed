import { AbasDeslizantes } from "./componente";

const painel = (t: string, d: string) => (
  <div className="rounded-xl border border-border bg-card p-6">
    <h3 className="text-xl font-bold">{t}</h3>
    <p className="mt-2 text-muted-foreground">{d}</p>
  </div>
);

export default function Demo() {
  return (
    <div className="mx-auto flex min-h-screen max-w-3xl flex-col items-start justify-center gap-4 px-4 py-16">
      <h1 className="text-balance text-3xl font-bold sm:text-4xl">Escolha o que você quer ver</h1>
      <p className="text-muted-foreground">Passe o mouse ou use as setas: a pílula acompanha. Toque para selecionar.</p>
      <AbasDeslizantes
        rotulo="Seções do curso"
        abas={[
          { id: "visao", rotulo: "Visão geral", conteudo: painel("Visão geral", "O que você vai aprender, em linhas gerais.") },
          { id: "modulos", rotulo: "Módulos", conteudo: painel("Módulos", "Oito módulos curtos, com exercício ao fim de cada um.") },
          { id: "bonus", rotulo: "Bônus", conteudo: painel("Bônus", "Modelos prontos e uma sessão de perguntas ao vivo.") },
          { id: "garantia", rotulo: "Garantia", conteudo: painel("Garantia", "Sete dias para testar sem risco.") },
        ]}
      />
    </div>
  );
}
