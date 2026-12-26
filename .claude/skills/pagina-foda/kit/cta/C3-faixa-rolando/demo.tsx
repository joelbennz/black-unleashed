import { FaixaRolando } from "./componente";
export default function Demo() {
  return (
    <main>
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Conteúdo antes da chamada</h2>
      </section>
      <FaixaRolando frase="Vagas abertas" texto="Quero entrar agora" href="#" />
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Conteúdo depois da chamada</h2>
      </section>
    </main>
  );
}
