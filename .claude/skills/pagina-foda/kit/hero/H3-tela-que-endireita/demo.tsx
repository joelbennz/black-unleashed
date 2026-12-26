import { TelaQueEndireita } from "./componente";

const mock = () =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1000'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#1d1b3a'/><stop offset='1' stop-color='#0f3a35'/></linearGradient></defs><rect width='1600' height='1000' fill='url(#g)'/><rect x='60' y='60' width='320' height='880' rx='24' fill='rgba(255,255,255,.07)'/><rect x='430' y='60' width='1110' height='120' rx='24' fill='rgba(255,255,255,.1)'/><rect x='430' y='220' width='350' height='330' rx='24' fill='#7c5cff'/><rect x='815' y='220' width='350' height='330' rx='24' fill='#22d3a6'/><rect x='1200' y='220' width='340' height='330' rx='24' fill='rgba(255,255,255,.12)'/><rect x='430' y='590' width='1110' height='350' rx='24' fill='rgba(255,255,255,.08)'/><polyline points='460,880 640,760 800,820 980,680 1160,740 1360,640 1510,700' fill='none' stroke='#22d3a6' stroke-width='10'/></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <TelaQueEndireita
        titulo="Seu painel de vendas, claro como nunca foi"
        subtitulo="Acompanhe cada lead, cada conversa e cada venda em uma única tela."
        imagem={mock()}
        alt="Painel de vendas"
      />
      <section className="mx-auto max-w-3xl px-5 py-32 text-center">
        <h2 className="text-3xl font-bold">Próxima seção da página</h2>
      </section>
    </main>
  );
}
