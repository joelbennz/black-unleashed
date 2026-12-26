import { PlanosComSeletor } from "./componente";
export default function Demo() {
  return (
    <div className="min-h-screen py-16">
      <h2 className="mb-8 text-center text-3xl font-bold">Escolha seu plano</h2>
      <PlanosComSeletor
        rotuloMensal="Mensal"
        rotuloAnual="Anual"
        notaAnual="Economize 2 meses no plano anual"
        seloDestaque="Mais escolhido"
        cta={{ texto: "Assinar", href: "#" }}
        planos={[
          { nome: "Essencial", mensal: 49, anual: 39, itens: ["1 projeto", "Suporte por e-mail", "Relatórios básicos"] },
          { nome: "Profissional", mensal: 99, anual: 79, destaque: true, itens: ["5 projetos", "Suporte prioritário", "Relatórios completos", "Integrações"] },
          { nome: "Agência", mensal: 249, anual: 199, itens: ["Projetos ilimitados", "Gerente de conta", "Marca própria"] },
        ]}
      />
    </div>
  );
}
