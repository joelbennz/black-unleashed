import { PilulaFlutuante } from "./componente";

export default function Demo() {
  return (
    <div>
      <PilulaFlutuante
        logo={<><span aria-hidden className="size-6 rounded-full bg-primary" />Marca</>}
        links={[
          { rotulo: "Método", href: "#metodo" },
          { rotulo: "Resultados", href: "#resultados" },
          { rotulo: "Preços", href: "#precos" },
          { rotulo: "Perguntas", href: "#faq" },
        ]}
        cta={{ texto: "Quero entrar", href: "#entrar" }}
      />
      <section className="flex min-h-screen flex-col items-center justify-center px-6 text-center">
        <h1 className="text-balance text-4xl font-bold sm:text-6xl">Uma pílula que acompanha a leitura</h1>
        <p className="mt-4 max-w-xl text-muted-foreground">Role a página para a pílula encolher. No celular, o botão abre o menu em coluna.</p>
      </section>
      {[1, 2, 3].map((n) => (
        <section key={n} className="mx-auto flex min-h-[70vh] max-w-3xl flex-col justify-center px-6">
          <h2 className="text-3xl font-bold">Seção {n}</h2>
          <p className="mt-3 text-muted-foreground">Texto de exemplo para dar altura à página.</p>
          <div className="mt-6 h-32 rounded-xl bg-gradient-to-br from-primary/40 to-accent/30" />
        </section>
      ))}
    </div>
  );
}
