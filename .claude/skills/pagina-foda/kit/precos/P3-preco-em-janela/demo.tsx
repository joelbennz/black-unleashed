import { PrecoEmJanela } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-6 px-6 text-center">
      <h2 className="text-3xl font-bold">Pronto para começar?</h2>
      <p className="max-w-md text-muted-foreground">O preço só aparece quando você pede. Clique no botão para ver.</p>
      <PrecoEmJanela
        textoBotao="Ver preço"
        plano={{
          nome: "Programa Completo",
          de: "R$ 1.997",
          por: "R$ 997",
          parcelas: "ou 12x de R$ 99,70",
          itens: ["12 aulas gravadas", "Planilhas e modelos", "Comunidade por 6 meses", "Atualizações vitalícias"],
          cta: { texto: "Quero entrar agora", href: "#" },
          garantia: "Garantia de 7 dias.",
        }}
      />
    </div>
  );
}
