import { FotoETexto } from "./componente";

const foto = (a: string, b: string) =>
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="400" height="500" fill="url(#g)"/><circle cx="200" cy="190" r="70" fill="rgba(255,255,255,.35)"/><path d="M60 500c0-110 60-170 140-170s140 60 140 170z" fill="rgba(255,255,255,.35)"/></svg>`,
  );

export default function Demo() {
  return (
    <div className="flex min-h-screen items-center py-16">
      <FotoETexto
        depoimentos={[
          { foto: foto("#7c5cff", "#22d3a6"), nome: "Mariana Costa", papel: "Dona de clínica de estética", frase: "Em dois meses dobrei a agenda e parei de depender de indicação. O passo a passo é direto e funciona." },
          { foto: foto("#f97316", "#7c5cff"), nome: "Rafael Souza", papel: "Consultor financeiro", frase: "Eu desconfiava, mas na terceira semana já tinha o primeiro cliente novo fechado pela página." },
          { foto: foto("#22d3a6", "#0ea5e9"), nome: "Juliana Prado", papel: "Nutricionista", frase: "Finalmente uma estrutura clara. Minha taxa de conversão saiu de 1% para quase 6%." },
        ]}
      />
    </div>
  );
}
