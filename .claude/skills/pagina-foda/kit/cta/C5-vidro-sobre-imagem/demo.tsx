import { VidroSobreImagem } from "./componente";

const fundo =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900' preserveAspectRatio='xMidYMid slice'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#ff7a59'/><stop offset='.5' stop-color='#7c5cff'/><stop offset='1' stop-color='#22d3a6'/></linearGradient></defs><rect width='1600' height='900' fill='url(#g)'/><circle cx='300' cy='200' r='220' fill='rgba(255,255,255,.25)'/><circle cx='1300' cy='700' r='300' fill='rgba(0,0,0,.25)'/><circle cx='900' cy='250' r='120' fill='rgba(255,255,255,.2)'/></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <section className="mx-auto max-w-3xl px-5 py-20 text-center">
        <h2 className="text-3xl font-bold">Conteúdo antes da chamada</h2>
      </section>
      <VidroSobreImagem
        imagem={fundo}
        titulo="Sua próxima etapa começa aqui"
        texto="Reserve agora e receba o plano completo ainda hoje, com acompanhamento de perto."
        cta={{ texto: "Reservar minha vaga", href: "#" }}
      />
    </main>
  );
}
