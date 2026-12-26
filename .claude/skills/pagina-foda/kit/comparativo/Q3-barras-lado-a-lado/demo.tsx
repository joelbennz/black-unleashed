import { BarrasLadoALado } from "./componente";

export default function Demo() {
  return (
    <div>
      <div className="flex h-[60vh] items-center justify-center px-6 text-center text-muted-foreground">
        Role para ver as barras crescerem
      </div>
      <BarrasLadoALado
        titulo="Por que clientes trocam para nós"
        subtitulo="Comparação feita com a média dos concorrentes diretos, em 2025."
        nomeNos="Nossa agência"
        nomeOutro="Concorrentes"
        sufixo="%"
        maximo={100}
        criterios={[
          { nome: "Clientes que renovam", nos: 92, outro: 61 },
          { nome: "Entregas no prazo", nos: 97, outro: 70 },
          { nome: "Retorno sobre o investimento", nos: 84, outro: 48 },
          { nome: "Tempo de resposta", nos: 95, outro: 35, rotuloNos: "2 h", rotuloOutro: "2 dias" },
        ]}
      />
      <div className="h-[40vh]" />
    </div>
  );
}
