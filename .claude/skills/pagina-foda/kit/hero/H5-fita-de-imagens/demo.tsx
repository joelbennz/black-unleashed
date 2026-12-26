import { FitaDeImagens } from "./componente";

const cores: [string, string][] = [
  ["#7c5cff", "#22d3a6"], ["#ff7a59", "#7c5cff"], ["#22d3a6", "#1e40af"], ["#f59e0b", "#be185d"],
  ["#0ea5e9", "#6d28d9"], ["#10b981", "#facc15"], ["#ec4899", "#4f46e5"], ["#14b8a6", "#f97316"],
  ["#FF4D58", "#06b6d4"], ["#ef4444", "#7c3aed"], ["#84cc16", "#0891b2"], ["#f43f5e", "#f59e0b"],
];
const foto = ([a, b]: [string, string], i: number) => ({
  src:
    "data:image/svg+xml;utf8," +
    encodeURIComponent(
      `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 480 320'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${a}'/><stop offset='1' stop-color='${b}'/></linearGradient></defs><rect width='480' height='320' fill='url(#g)'/><circle cx='${120 + (i % 4) * 70}' cy='130' r='56' fill='rgba(255,255,255,.35)'/><rect x='60' y='220' width='${200 + (i % 3) * 60}' height='22' rx='11' fill='rgba(255,255,255,.45)'/></svg>`,
    ),
  alt: `Foto de exemplo ${i + 1}`,
});

export default function Demo() {
  return (
    <main>
      <FitaDeImagens
        imagens={cores.map(foto)}
        titulo="Resultados reais de quem já aplicou o método"
        subtitulo="Centenas de negócios locais já transformaram a presença online com a nossa equipe."
        cta={{ texto: "Quero o meu resultado", href: "#" }}
      />
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Próxima seção</h2>
      </section>
    </main>
  );
}
