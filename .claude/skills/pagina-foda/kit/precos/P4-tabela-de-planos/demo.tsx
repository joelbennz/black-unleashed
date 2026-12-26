import { TabelaDePlanos } from "./componente";
export default function Demo() {
  return (
    <div className="min-h-screen py-16">
      <h2 className="mb-10 text-center text-3xl font-bold">Compare os planos</h2>
      <TabelaDePlanos
        seloRecomendado="Recomendado"
        planos={[
          { nome: "Básico", preco: "R$ 49/mês", cta: { texto: "Começar", href: "#" } },
          { nome: "Pro", preco: "R$ 99/mês", recomendado: true, cta: { texto: "Quero o Pro", href: "#" } },
          { nome: "Agência", preco: "R$ 249/mês", cta: { texto: "Falar com a gente", href: "#" } },
        ]}
        recursos={[
          { nome: "Projetos", valores: ["1", "5", "Ilimitados"] },
          { nome: "Relatórios completos", valores: [false, true, true] },
          { nome: "Integrações", valores: [false, true, true] },
          { nome: "Suporte", valores: ["E-mail", "Prioritário", "Gerente de conta"] },
          { nome: "Marca própria", valores: [false, false, true] },
        ]}
      />
    </div>
  );
}
