import { TextoFixoImagens } from "./componente";

const img = (a: string, b: string, t: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 600'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${a}'/><stop offset='1' stop-color='${b}'/></linearGradient></defs><rect width='800' height='600' fill='url(#g)'/><circle cx='620' cy='160' r='90' fill='rgba(255,255,255,.2)'/><rect x='80' y='300' width='420' height='24' rx='12' fill='rgba(255,255,255,.5)'/><rect x='80' y='350' width='300' height='24' rx='12' fill='rgba(255,255,255,.35)'/><text x='80' y='240' font-size='72' font-family='sans-serif' font-weight='700' fill='rgba(255,255,255,.95)'>${t}</text></svg>`,
  );

const cenas = [
  { titulo: "Você conta o que vende", texto: "Em uma conversa curta entendemos seu produto, seu público e o que faz alguém dizer sim.", imagem: img("#6d4aff", "#1fd1a5", "Conversa"), alt: "Ilustração da primeira etapa" },
  { titulo: "Nós montamos a estrutura", texto: "Cada bloco da página é escolhido pelo papel que cumpre: atrair, provar, ofertar e fechar.", imagem: img("#ff7a59", "#6d4aff", "Estrutura"), alt: "Ilustração da segunda etapa" },
  { titulo: "Você aprova e publica", texto: "Revise no celular, peça ajustes e coloque no ar com um clique. Sem dor de cabeça técnica.", imagem: img("#1fd1a5", "#2563eb", "Publicar"), alt: "Ilustração da terceira etapa" },
  { titulo: "Acompanhe e melhore", texto: "Os números chegam toda semana e cada teste deixa a página um pouco melhor que a anterior.", imagem: img("#f59e0b", "#e11d48", "Melhorar"), alt: "Ilustração da quarta etapa" },
];

export default function Demo() {
  return (
    <div>
      <div className="flex h-[60vh] items-center justify-center px-6 text-center">
        <p className="text-2xl font-semibold text-muted-foreground">Role para ver o texto acompanhar as imagens</p>
      </div>
      <TextoFixoImagens titulo="Como trabalhamos" cenas={cenas} />
      <div className="flex h-[50vh] items-center justify-center px-6 text-center">
        <p className="text-2xl font-semibold text-muted-foreground">Fim da seção</p>
      </div>
    </div>
  );
}
