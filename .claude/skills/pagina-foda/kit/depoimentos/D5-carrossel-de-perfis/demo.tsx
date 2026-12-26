import { CarrosselDePerfis } from "./componente";

const foto = (a: string, b: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="160" height="160" fill="url(#g)"/><circle cx="80" cy="64" r="26" fill="rgba(255,255,255,.4)"/><path d="M28 160c0-44 24-64 52-64s52 20 52 64z" fill="rgba(255,255,255,.4)"/></svg>`);

export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col justify-center gap-8 py-12">
      <h2 className="px-6 text-center text-3xl font-bold">Histórias reais</h2>
      <CarrosselDePerfis
        perfis={[
          { nome: "Mariana Costa", resultado: "Agenda dobrada em 2 meses", frase: "Parei de depender de indicação.", foto: foto("#7c5cff", "#22d3a6") },
          { nome: "Rafael Souza", resultado: "+12 clientes novos", frase: "Primeiro fechamento na terceira semana.", foto: foto("#f97316", "#7c5cff") },
          { nome: "Juliana Prado", resultado: "Conversão de 1% para 6%", frase: "Finalmente uma estrutura clara.", foto: foto("#22d3a6", "#0ea5e9") },
          { nome: "Pedro Alves", resultado: "Ticket médio +40%", frase: "Clareza sobre o que falar e para quem.", foto: foto("#ec4899", "#7c5cff") },
          { nome: "Camila Rocha", resultado: "Turma cheia em 5 dias", frase: "A página explica a oferta por mim.", foto: foto("#0ea5e9", "#22d3a6") },
          { nome: "Lucas Moura", resultado: "Faturamento 3x", frase: "Pacientes chegam sabendo o que querem.", foto: foto("#eab308", "#f97316") },
        ]}
      />
    </div>
  );
}
