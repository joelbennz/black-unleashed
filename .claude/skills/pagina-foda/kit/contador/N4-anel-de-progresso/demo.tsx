import { AnelDeProgresso } from "./componente";

export default function Demo() {
  return (
    <div>
      <section className="flex min-h-[60vh] items-center justify-center px-4 text-center">
        <h1 className="text-balance text-3xl font-bold sm:text-4xl">Role para ver as vagas da turma</h1>
      </section>
      <section className="mx-auto max-w-4xl px-4 py-16">
        <h2 className="mb-10 text-center text-2xl font-bold">Turma de março</h2>
        <div className="flex flex-wrap items-start justify-center gap-10">
          <div className="text-center">
            <AnelDeProgresso ocupadas={42} total={50} rotulo="Vagas preenchidas da turma de março" legenda="42 de 50 vagas" tamanho={180} />
            <p className="mt-3 text-sm text-muted-foreground">Restam 8 vagas</p>
          </div>
          <div className="text-center">
            <AnelDeProgresso porcentagem={68} rotulo="Material liberado" legenda="material liberado" tamanho={140} espessura={10} />
          </div>
          <div className="text-center">
            <AnelDeProgresso porcentagem={100} rotulo="Turma lotada" legenda="lotada" tamanho={110} espessura={8} />
          </div>
        </div>
      </section>
      <section className="h-[70vh]" />
    </div>
  );
}
