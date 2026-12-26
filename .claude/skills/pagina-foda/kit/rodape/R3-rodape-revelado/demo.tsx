import { RodapeRevelado } from "./componente";

function Secao({ n, titulo }: { n: number; titulo: string }) {
  return (
    <section className="flex min-h-[70vh] flex-col items-center justify-center border-b border-border px-6 text-center">
      <span className="text-sm text-muted-foreground">Seção {n}</span>
      <h2 className="mt-2 text-3xl font-bold">{titulo}</h2>
      <p className="mt-3 max-w-md text-muted-foreground">Role até o fim: a página sobe e o rodapé aparece por baixo.</p>
    </section>
  );
}

function Rodape() {
  return (
    <footer className="flex h-[420px] flex-col justify-between bg-primary px-6 py-12 text-primary-foreground">
      <div className="mx-auto w-full max-w-6xl">
        <p className="text-3xl font-bold md:text-5xl">Vamos construir juntos?</p>
        <ul className="mt-6 flex flex-wrap gap-x-6 gap-y-2 text-sm">
          <li><a className="underline underline-offset-4" href="#">Contato</a></li>
          <li><a className="underline underline-offset-4" href="#">Privacidade</a></li>
          <li><a className="underline underline-offset-4" href="#">Termos</a></li>
        </ul>
      </div>
      <p className="mx-auto w-full max-w-6xl font-mono text-xs">© 2027 Empresa Exemplo Ltda. · CNPJ 00.000.000/0001-00</p>
    </footer>
  );
}

export default function Demo() {
  return (
    <RodapeRevelado rodape={<Rodape />}>
      <Secao n={1} titulo="Primeira seção" />
      <Secao n={2} titulo="Segunda seção" />
      <Secao n={3} titulo="Terceira seção" />
    </RodapeRevelado>
  );
}
