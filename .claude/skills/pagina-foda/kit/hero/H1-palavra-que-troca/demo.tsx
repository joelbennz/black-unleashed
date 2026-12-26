import { PalavraQueTroca } from "./componente";
export default function Demo() {
  return (
    <main>
      <PalavraQueTroca
        selo="Método validado com 1.200 alunos"
        antes="Venda mais com"
        palavras={["copy", "oferta", "método", "clareza"]}
        depois="que converte"
        subtitulo="Um passo a passo simples para transformar quem visita sua página em cliente, sem depender de sorte nem de anúncio caro."
        cta={{ texto: "Quero começar agora", href: "#" }}
        ctaSecundario={{ texto: "Ver como funciona", href: "#" }}
      />
    </main>
  );
}
