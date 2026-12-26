import { ContagemRegressiva } from "./componente";
// data calculada a partir de agora: +3 dias, 4 h e 12 min
const daqui3Dias = new Date(Date.now() + ((3 * 24 + 4) * 60 + 12) * 60 * 1000);
const passada = new Date(Date.now() - 60 * 1000);
export default function Demo() {
  return (
    <main className="mx-auto flex min-h-screen max-w-3xl flex-col items-center justify-center gap-10 px-4 py-16 text-center">
      <section className="space-y-4">
        <h1 className="text-3xl font-bold sm:text-5xl">A oferta termina em</h1>
        <ContagemRegressiva ate={daqui3Dias} textoFinal="Oferta encerrada" />
      </section>
      <section className="space-y-3">
        <p className="text-sm text-muted-foreground">Estado final (data no passado):</p>
        <ContagemRegressiva ate={passada} textoFinal="Oferta encerrada. Entre na lista de espera." />
      </section>
    </main>
  );
}
