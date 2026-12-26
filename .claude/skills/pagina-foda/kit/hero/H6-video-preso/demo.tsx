import { VideoPreso } from "./componente";
import video from "./demo-fundo.webm";

const poster =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#2a1a6e'/><stop offset='1' stop-color='#0e5c4d'/></linearGradient></defs><rect width='1600' height='900' fill='url(#g)'/></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h1 className="text-4xl font-bold">Role para ver a história</h1>
        <p className="mt-4 text-muted-foreground">O vídeo abaixo fica preso enquanto os textos aparecem.</p>
      </section>
      <VideoPreso
        video={video}
        poster={poster}
        momentos={[
          { em: 0.05, texto: "Você trabalha muito e vende pouco." },
          { em: 0.35, texto: "O problema não é o produto." },
          { em: 0.65, texto: "É a página que não explica o valor." },
        ]}
      />
      <section className="mx-auto max-w-3xl px-5 py-32 text-center">
        <h2 className="text-3xl font-bold">E aqui a rolagem solta</h2>
      </section>
    </main>
  );
}
