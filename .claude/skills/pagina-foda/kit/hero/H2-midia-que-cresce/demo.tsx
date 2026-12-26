import { MidiaQueCresce } from "./componente";

const svg = (a: string, b: string, t: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${a}'/><stop offset='1' stop-color='${b}'/></linearGradient></defs><rect width='1600' height='900' fill='url(#g)'/><circle cx='800' cy='450' r='90' fill='rgba(255,255,255,.85)'/><path d='M770 400 L770 500 L860 450Z' fill='${a}'/><text x='800' y='700' font-size='56' text-anchor='middle' fill='rgba(255,255,255,.8)' font-family='sans-serif'>${t}</text></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <div className="bg-muted px-5 py-4 text-center text-sm text-muted-foreground">Faixa de aviso antes do herói</div>
      <MidiaQueCresce
        titulo="Assista e veja como duplicar suas vendas em 30 dias"
        midia={svg("#6d4aff", "#12b886", "Vídeo de apresentação")}
        poster={svg("#6d4aff", "#12b886", "Vídeo de apresentação")}
        alt="Vídeo de apresentação do método"
      />
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Depois do vídeo, a página continua normal</h2>
        <p className="mt-4 text-muted-foreground">Esta seção só existe para provar que a rolagem segue livre ao fim do efeito.</p>
      </section>
    </main>
  );
}
