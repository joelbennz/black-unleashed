import { LuzDeLuminaria } from "./componente";

export default function Demo() {
  return (
    <main>
      <section className="px-6 py-16 text-center">
        <p className="text-sm text-muted-foreground">Seção anterior da página</p>
      </section>
      <LuzDeLuminaria className="min-h-[34rem]">
        <div className="mx-auto flex min-h-[34rem] max-w-3xl flex-col items-center justify-center gap-6 px-6 py-20 text-center">
          <span className="rounded-full border border-border bg-card/60 px-4 py-1 text-xs text-muted-foreground">Luz de luminária</span>
          <h1 className="text-4xl font-bold tracking-tight sm:text-6xl">Venda mais com uma página que convence</h1>
          <p className="max-w-xl text-base text-muted-foreground sm:text-lg">O fundo fica atrás do conteúdo e não atrapalha a leitura nem o clique nos botões.</p>
          <a href="#" className="rounded-full bg-primary px-7 py-4 font-semibold text-primary-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">Quero começar</a>
        </div>
      </LuzDeLuminaria>
      <section className="px-6 py-16 text-center">
        <p className="text-sm text-muted-foreground">Seção seguinte da página</p>
      </section>
    </main>
  );
}
