import { CabecalhoFixo } from "./componente";

const bloco = (t: string, i: number) => (
  <section key={i} className="mx-auto flex min-h-[70vh] max-w-3xl flex-col justify-center px-6">
    <h2 className="text-3xl font-bold">{t}</h2>
    <p className="mt-3 text-muted-foreground">Texto de exemplo para dar altura à página e mostrar o cabeçalho ganhando fundo desfocado por cima do conteúdo que passa.</p>
    <div className="mt-6 h-32 rounded-xl bg-gradient-to-br from-primary/40 to-accent/30" />
  </section>
);

export default function Demo() {
  return (
    <div>
      <CabecalhoFixo
        logo={<><span aria-hidden className="size-6 rounded-md bg-primary" />Marca</>}
        links={[
          { rotulo: "Método", href: "#metodo" },
          { rotulo: "Resultados", href: "#resultados" },
          { rotulo: "Preços", href: "#precos" },
          { rotulo: "Perguntas", href: "#faq" },
        ]}
        cta={{ texto: "Quero entrar", href: "#entrar" }}
      />
      <section className="flex min-h-screen flex-col items-center justify-center px-6 text-center">
        <h1 className="text-balance text-4xl font-bold sm:text-6xl">Venda mais com um processo simples</h1>
        <p className="mt-4 max-w-xl text-muted-foreground">Role a página: o cabeçalho ganha fundo ao sair do topo. No celular, use o botão de menu.</p>
      </section>
      {["Como funciona", "Resultados", "Preços"].map(bloco)}
    </div>
  );
}
