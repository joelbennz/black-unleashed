import { OfertaUnica } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen items-center justify-center px-4 py-16">
      <OfertaUnica
        selo="Oferta de lançamento"
        nome="Programa Completo"
        de="R$ 1.997"
        por="R$ 997"
        parcelas="ou 12x de R$ 99,70 no cartão"
        itens={["12 aulas gravadas passo a passo", "Planilhas e modelos prontos", "Comunidade com suporte por 6 meses", "Atualizações vitalícias"]}
        cta={{ texto: "Quero entrar agora", href: "#" }}
        garantia="Garantia incondicional de 7 dias. Sem perguntas."
      />
    </div>
  );
}
