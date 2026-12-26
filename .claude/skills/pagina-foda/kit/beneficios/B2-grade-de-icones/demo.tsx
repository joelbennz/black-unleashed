import { Zap, ShieldCheck, Smartphone, LineChart, Headphones, Rocket } from "lucide-react";
import { GradeDeIcones } from "./componente";

const itens = [
  { icone: <Zap />, titulo: "Entrega rápida", texto: "Sua página no ar em até 5 dias úteis, sem fila e sem burocracia." },
  { icone: <ShieldCheck />, titulo: "Garantia de 7 dias", texto: "Não gostou? Devolvemos o valor por inteiro, sem perguntas." },
  { icone: <Smartphone />, titulo: "Feito para o celular", texto: "Carrega rápido e funciona bem em qualquer tela, até na mais simples." },
  { icone: <LineChart />, titulo: "Números claros", texto: "Painel simples mostrando de onde vêm seus contatos e vendas." },
  { icone: <Headphones />, titulo: "Suporte de verdade", texto: "Gente de carne e osso respondendo no WhatsApp em horário comercial." },
  { icone: <Rocket />, titulo: "Pronto para crescer", texto: "A estrutura aguenta o aumento de tráfego quando as vendas decolarem." },
];

export default function Demo() {
  return <GradeDeIcones titulo="Tudo o que você precisa para vender" subtitulo="Seis motivos para começar hoje." itens={itens} />;
}
