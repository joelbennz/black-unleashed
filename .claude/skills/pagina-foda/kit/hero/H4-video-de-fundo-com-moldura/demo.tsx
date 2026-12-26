import { VideoDeFundoComMoldura } from "./componente";
import video from "./demo-fundo.webm";

const poster =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#2a1a6e'/><stop offset='1' stop-color='#0e5c4d'/></linearGradient></defs><rect width='1600' height='900' fill='url(#g)'/></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <VideoDeFundoComMoldura
        video={video}
        poster={poster}
        titulo="Seu negócio merece uma página que vende sozinha"
        subtitulo="Criamos a estrutura, o texto e o visual. Você só recebe os clientes."
        cta={{ texto: "Quero minha página", href: "#" }}
      />
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Próxima seção</h2>
        <p className="mt-4 text-muted-foreground">Conteúdo logo abaixo do herói.</p>
      </section>
    </main>
  );
}
