import { NumeroQueSobe } from "./componente";
export default function Demo() {
  return (
    <div>
      <section className="flex min-h-screen items-center justify-center px-6 text-center">
        <div>
          <h1 className="text-3xl font-bold sm:text-5xl">Resultados que falam por si</h1>
          <p className="mt-3 text-muted-foreground">Role para ver os números subirem.</p>
        </div>
      </section>
      <section className="mx-auto grid max-w-4xl gap-10 px-6 py-24 text-center sm:grid-cols-3">
        <NumeroQueSobe valor={12480} prefixo="+" legenda="alunos formados" />
        <NumeroQueSobe valor={97.5} sufixo="%" casas={1} legenda="de satisfação" />
        <NumeroQueSobe valor={3.2} prefixo="R$ " sufixo=" mi" casas={1} legenda="faturados pelos alunos" />
      </section>
      <section className="h-[60vh]" />
    </div>
  );
}
