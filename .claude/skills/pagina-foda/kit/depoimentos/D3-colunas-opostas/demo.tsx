import { ColunasOpostas } from "./componente";

const lista = [
  { nome: "Mariana C.", papel: "Clínica de estética", frase: "Dobrei a agenda em dois meses e parei de depender de indicação." },
  { nome: "Rafael S.", papel: "Consultor", frase: "Primeiro cliente novo na terceira semana, sem gastar com anúncio." },
  { nome: "Juliana P.", papel: "Nutricionista", frase: "Minha conversão foi de 1% para quase 6%." },
  { nome: "Pedro A.", papel: "Arquiteto", frase: "Clareza total sobre o que falar e para quem." },
  { nome: "Camila R.", papel: "Mentora", frase: "Parei de explicar a oferta toda vez: a página explica por mim." },
  { nome: "Lucas M.", papel: "Dentista", frase: "Pacientes chegam já sabendo o que querem e quanto custa." },
  { nome: "Aline T.", papel: "Personal trainer", frase: "Lotei as turmas do trimestre em uma semana." },
  { nome: "Bruno F.", papel: "Advogado", frase: "Consigo filtrar quem realmente quer contratar." },
  { nome: "Sofia L.", papel: "Designer", frase: "Triplicou o número de contatos qualificados." },
];

export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col justify-center gap-8 py-12">
      <h2 className="px-6 text-center text-3xl font-bold">Resultados de quem aplicou</h2>
      <ColunasOpostas depoimentos={lista} />
    </div>
  );
}
