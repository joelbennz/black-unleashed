import { SeloGarantia } from "./componente";
export default function Demo() {
  return (
    <main className="mx-auto flex min-h-screen max-w-3xl flex-col items-center justify-center gap-8 px-6 py-16 text-center">
      <h1 className="text-3xl font-bold sm:text-5xl">Teste sem risco nenhum</h1>
      <p className="max-w-md text-muted-foreground">Entre, aplique o método e, se não gostar, devolvemos cada centavo. Passe o mouse no selo (no celular ele balança sozinho).</p>
      <SeloGarantia textoAnel="Garantia incondicional" destaque="7" legenda="dias" />
      <div className="flex flex-wrap items-center justify-center gap-6">
        <SeloGarantia textoAnel="Satisfação garantida" destaque="30" legenda="dias" tamanho={140} />
        <SeloGarantia textoAnel="Dinheiro de volta" destaque="100%" tamanho={140} />
      </div>
    </main>
  );
}
