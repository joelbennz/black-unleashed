import { AntesEDepoisLarguraTotal } from "./componente";

const cena = (c1: string, c2: string, confusa: boolean) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${c1}'/><stop offset='1' stop-color='${c2}'/></linearGradient></defs><rect width='1600' height='900' fill='url(#g)'/>` +
      (confusa
        ? `<rect x='140' y='120' width='480' height='90' rx='8' fill='#888' opacity='.7' transform='rotate(-5 380 165)'/><rect x='700' y='200' width='700' height='60' rx='8' fill='#777' opacity='.7'/><rect x='220' y='380' width='320' height='320' fill='#999' opacity='.6' transform='rotate(9 380 540)'/><rect x='820' y='420' width='480' height='44' fill='#777' opacity='.7' transform='rotate(-3 1060 440)'/><text x='400' y='830' font-size='72' font-family='sans-serif' fill='#eee' text-anchor='middle' font-weight='700'>Antes</text>`
        : `<rect x='160' y='110' width='1280' height='130' rx='28' fill='rgba(255,255,255,.92)'/><rect x='160' y='290' width='610' height='400' rx='28' fill='rgba(255,255,255,.72)'/><rect x='830' y='290' width='610' height='180' rx='28' fill='rgba(255,255,255,.72)'/><rect x='830' y='510' width='610' height='180' rx='90' fill='rgba(255,255,255,.96)'/><text x='1200' y='830' font-size='72' font-family='sans-serif' fill='#fff' text-anchor='middle' font-weight='700'>Depois</text>`) +
      `</svg>`,
  );

export default function Demo() {
  return (
    <div>
      <section className="mx-auto max-w-3xl px-4 py-16 text-center">
        <h1 className="text-balance text-3xl font-bold sm:text-5xl">A mesma oferta, uma página que converte</h1>
        <p className="mt-4 text-muted-foreground">Arraste a barra para ver o resultado do redesenho.</p>
      </section>
      <AntesEDepoisLarguraTotal
        antes={cena("#4b4b52", "#2f2f35", true)}
        depois={cena("#6d4aff", "#1fd1a5", false)}
        altAntes="Página antiga, confusa e cheia de elementos soltos"
        altDepois="Página nova, organizada em blocos claros"
        dica="Arraste a barra, toque na imagem ou use as setas do teclado."
      />
      <section className="mx-auto max-w-3xl px-4 py-16 text-center">
        <p className="text-muted-foreground">Mais conversão com o mesmo tráfego.</p>
      </section>
    </div>
  );
}
