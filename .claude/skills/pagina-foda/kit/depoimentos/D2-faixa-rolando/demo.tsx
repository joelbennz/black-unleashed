import { FaixaRolando } from "./componente";

const foto = (a: string, b: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80"><defs><linearGradient id="g"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="80" height="80" fill="url(#g)"/></svg>`);

const lista = [
  { nome: "Mariana C.", papel: "Clínica de estética", frase: "Dobrei a agenda em dois meses.", foto: foto("#7c5cff", "#22d3a6") },
  { nome: "Rafael S.", papel: "Consultor", frase: "Primeiro cliente novo na terceira semana, sem anúncio.", foto: foto("#f97316", "#7c5cff") },
  { nome: "Juliana P.", papel: "Nutricionista", frase: "Minha conversão foi de 1% para quase 6%.", foto: foto("#22d3a6", "#0ea5e9") },
  { nome: "Pedro A.", papel: "Arquiteto", frase: "Clareza total sobre o que falar e para quem.", foto: foto("#ec4899", "#7c5cff") },
  { nome: "Camila R.", papel: "Mentora", frase: "Parei de explicar a oferta toda vez: a página explica por mim.", foto: foto("#0ea5e9", "#22d3a6") },
  { nome: "Lucas M.", papel: "Dentista", frase: "Pacientes chegam já sabendo o que querem.", foto: foto("#eab308", "#f97316") },
];

export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col justify-center gap-10 py-16">
      <h2 className="px-6 text-center text-3xl font-bold">Quem já usou</h2>
      <FaixaRolando depoimentos={lista} />
    </div>
  );
}
