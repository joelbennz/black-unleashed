import { AntesEDepois } from "./componente";

const cena = (fundo1: string, fundo2: string, bagunca: boolean) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 625'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${fundo1}'/><stop offset='1' stop-color='${fundo2}'/></linearGradient></defs><rect width='1000' height='625' fill='url(#g)'/>` +
      (bagunca
        ? `<rect x='90' y='80' width='300' height='60' rx='6' fill='#888' opacity='.7' transform='rotate(-6 240 110)'/><rect x='420' y='140' width='460' height='40' rx='6' fill='#777' opacity='.7'/><rect x='140' y='260' width='200' height='200' fill='#999' opacity='.6' transform='rotate(8 240 360)'/><rect x='520' y='280' width='320' height='30' fill='#777' opacity='.7' transform='rotate(-3 680 295)'/><text x='500' y='560' font-size='60' font-family='sans-serif' fill='#eee' text-anchor='middle' font-weight='700'>Página confusa</text>`
        : `<rect x='100' y='80' width='800' height='90' rx='20' fill='rgba(255,255,255,.9)'/><rect x='100' y='210' width='380' height='260' rx='20' fill='rgba(255,255,255,.7)'/><rect x='520' y='210' width='380' height='120' rx='20' fill='rgba(255,255,255,.7)'/><rect x='520' y='350' width='380' height='120' rx='60' fill='rgba(255,255,255,.95)'/><text x='500' y='560' font-size='60' font-family='sans-serif' fill='#fff' text-anchor='middle' font-weight='700'>Página que vende</text>`) +
      `</svg>`,
  );

export default function Demo() {
  return (
    <div className="mx-auto max-w-4xl px-4 py-16">
      <h2 className="mb-8 text-center text-3xl font-bold">Veja a diferença</h2>
      <AntesEDepois antes={cena("#4b4b52", "#2f2f35", true)} depois={cena("#6d4aff", "#1fd1a5", false)} altAntes="Página antiga, confusa" altDepois="Página nova, organizada" />
      <p className="mt-4 text-center text-sm text-muted-foreground">Arraste a barra para comparar.</p>
    </div>
  );
}
