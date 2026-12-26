import { NosXOutros } from "./componente";

export default function Demo() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-16">
      <h2 className="mb-2 text-center text-3xl font-bold">Por que escolher a nossa agência</h2>
      <p className="mb-10 text-center text-muted-foreground">Compare o que você recebe de cada lado.</p>
      <NosXOutros
        legenda="Comparação entre a nossa agência e agências comuns"
        nomeNos="Nós"
        nomeOutros="Agências comuns"
        linhas={[
          { criterio: "Página feita em 7 dias", nos: true, outros: false },
          { criterio: "Texto escrito por especialista em vendas", nos: true, outros: false },
          { criterio: "Relatório semanal com números", nos: true, outros: true },
          { criterio: "Contrato sem fidelidade", nos: true, outros: false },
          { criterio: "Prazo de resposta", nos: "2 horas", outros: "3 dias" },
          { criterio: "Suporte pelo WhatsApp", nos: true, outros: false },
        ]}
      />
    </div>
  );
}
