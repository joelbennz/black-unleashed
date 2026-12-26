import { PilhaDeValor } from "./componente";
export default function Demo() {
  return (
    <div>
      <section className="flex min-h-[60vh] flex-col items-center justify-center px-6 text-center">
        <h2 className="text-3xl font-bold">Tudo o que você leva</h2>
        <p className="mt-3 text-muted-foreground">Role para ver o valor se somar.</p>
      </section>
      <PilhaDeValor
        rotuloTotal="Valor total"
        rotuloPreco="Hoje você paga apenas"
        precoFinal={997}
        cta={{ texto: "Quero tudo isso", href: "#" }}
        itens={[
          { nome: "Curso completo em vídeo", valor: 1500 },
          { nome: "Planilhas e modelos prontos", valor: 497 },
          { nome: "Comunidade por 6 meses", valor: 600 },
          { nome: "Mentoria em grupo ao vivo", valor: 900 },
          { nome: "Bônus: checklist de lançamento", valor: 197 },
          { nome: "Atualizações vitalícias", valor: 400 },
        ]}
      />
      <section className="flex min-h-[60vh] items-center justify-center px-6 text-center text-muted-foreground">Depois do preço</section>
    </div>
  );
}
