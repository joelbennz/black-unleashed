import { AbasComImagem } from "./componente";

const img = (a: string, b: string, t: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 600'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${a}'/><stop offset='1' stop-color='${b}'/></linearGradient></defs><rect width='800' height='600' fill='url(#g)'/><rect x='80' y='90' width='640' height='420' rx='24' fill='rgba(255,255,255,.14)'/><circle cx='170' cy='170' r='28' fill='rgba(255,255,255,.55)'/><rect x='220' y='150' width='300' height='20' rx='10' fill='rgba(255,255,255,.55)'/><rect x='120' y='260' width='560' height='16' rx='8' fill='rgba(255,255,255,.35)'/><rect x='120' y='300' width='480' height='16' rx='8' fill='rgba(255,255,255,.35)'/><text x='400' y='450' font-size='56' font-family='sans-serif' font-weight='700' fill='rgba(255,255,255,.9)' text-anchor='middle'>${t}</text></svg>`,
  );

const abas = [
  { rotulo: "Página", titulo: "Página de venda que converte", texto: "Estrutura pensada para levar o visitante da curiosidade até o botão de compra, sem distrações.", imagem: img("#6d4aff", "#1fd1a5", "Página"), alt: "Exemplo de página de venda" },
  { rotulo: "Anúncios", titulo: "Anúncios prontos para rodar", texto: "Criativos e textos testados para atrair a pessoa certa e baixar o custo de cada contato.", imagem: img("#ff7a59", "#6d4aff", "Anúncios"), alt: "Exemplo de anúncios" },
  { rotulo: "Relatórios", titulo: "Relatório semanal simples", texto: "Um resumo curto, em português, dizendo o que subiu, o que caiu e o que faremos a seguir.", imagem: img("#1fd1a5", "#2563eb", "Relatórios"), alt: "Exemplo de relatório" },
];

export default function Demo() {
  return <AbasComImagem titulo="Conheça cada parte do método" subtitulo="Toque em uma aba para ver os detalhes." abas={abas} />;
}
