import { RodapeMinimo } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col">
      <main className="flex-1 px-6 py-24 text-center">
        <h1 className="text-3xl font-bold">Página de exemplo</h1>
        <p className="mt-3 text-muted-foreground">Conteúdo qualquer acima do rodapé mínimo.</p>
      </main>
      <RodapeMinimo
        links={[
          { texto: "Termos de uso", href: "#" },
          { texto: "Privacidade", href: "#" },
          { texto: "Política de reembolso", href: "#" },
          { texto: "Contato", href: "#" },
        ]}
        razao="Empresa Exemplo Ltda."
        cnpj="00.000.000/0001-00"
        ano={2027}
      />
    </div>
  );
}
