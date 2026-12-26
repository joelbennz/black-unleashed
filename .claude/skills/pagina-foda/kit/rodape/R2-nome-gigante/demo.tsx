import { NomeGigante } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col">
      <main className="flex-1 px-6 py-24 text-center">
        <h1 className="text-3xl font-bold">Página de exemplo</h1>
        <p className="mt-3 text-muted-foreground">O nome da marca fica enorme na base.</p>
      </main>
      <NomeGigante
        marca="Sua Marca"
        links={[
          { texto: "Início", href: "#" },
          { texto: "Método", href: "#" },
          { texto: "Resultados", href: "#" },
          { texto: "Instagram", href: "#" },
          { texto: "Contato", href: "#" },
        ]}
      />
    </div>
  );
}
