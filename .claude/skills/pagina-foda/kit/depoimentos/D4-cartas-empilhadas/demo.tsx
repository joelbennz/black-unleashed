import { CartasEmpilhadas } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-8 py-12">
      <h2 className="px-6 text-center text-3xl font-bold">O que dizem</h2>
      <p className="-mt-4 text-sm text-muted-foreground">Arraste a carta de cima.</p>
      <CartasEmpilhadas
        depoimentos={[
          { nome: "Mariana Costa", papel: "Clínica de estética", frase: "Dobrei a agenda em dois meses e parei de depender de indicação." },
          { nome: "Rafael Souza", papel: "Consultor financeiro", frase: "Primeiro cliente novo na terceira semana, sem gastar com anúncio." },
          { nome: "Juliana Prado", papel: "Nutricionista", frase: "Minha conversão foi de 1% para quase 6%. Mudou o jogo." },
          { nome: "Pedro Alves", papel: "Arquiteto", frase: "Clareza total sobre o que falar e para quem." },
        ]}
      />
    </div>
  );
}
