import { EstiloChat } from "./componente";

const itens = [
  { pergunta: "Quanto tempo leva para ficar pronto?", resposta: "Cinco dias úteis depois que você nos envia o material. Se tiver pressa, temos entrega expressa em 48 horas." },
  { pergunta: "Vocês dão garantia?", resposta: "Sim: são 7 dias para testar. Se não gostar, devolvemos o valor inteiro." },
  { pergunta: "Preciso saber mexer em computador?", resposta: "Nada disso. A gente cuida de toda a parte técnica e você só aprova." },
  { pergunta: "Posso cancelar quando quiser?", resposta: "Pode, sem multa e sem burocracia. É só avisar pelo WhatsApp." },
];

export default function Demo() {
  return <EstiloChat titulo="Pergunte à vontade" subtitulo="Toque em uma pergunta e veja a resposta chegar." itens={itens} atendente="Equipe" />;
}
