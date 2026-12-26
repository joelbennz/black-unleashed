import { PassoAPassoEmpilhado } from "./componente";

const passos = [
  { titulo: "Você faz o diagnóstico gratuito", texto: "Em 10 minutos respondemos o que trava suas vendas hoje e qual é o caminho mais curto até o primeiro resultado." },
  { titulo: "Montamos sua página de venda", texto: "Textos, imagens e oferta prontos em até 5 dias, já no tom da sua marca e testados no celular." },
  { titulo: "Colocamos o tráfego para rodar", texto: "Anúncios configurados, pixel conferido e uma meta clara de custo por contato para acompanhar." },
  { titulo: "Ajustamos toda semana", texto: "Olhamos os números juntos, cortamos o que não funciona e dobramos a aposta no que traz cliente." },
  { titulo: "Você escala com segurança", texto: "Com o processo redondo, aumentamos o investimento aos poucos sem perder a margem." },
];

export default function Demo() {
  return (
    <div>
      <div className="flex h-[60vh] items-center justify-center px-6 text-center">
        <p className="text-2xl font-semibold text-muted-foreground">Role para ver os passos se empilharem</p>
      </div>
      <PassoAPassoEmpilhado titulo="Como funciona, em 5 passos" subtitulo="Do primeiro contato até a venda recorrente, sem enrolação." passos={passos} />
      <div className="flex h-[70vh] items-center justify-center px-6 text-center">
        <p className="text-2xl font-semibold text-muted-foreground">Fim da seção</p>
      </div>
    </div>
  );
}
