import { SanfonaSimples } from "./componente";

const itens = [
  { pergunta: "Como recebo o acesso depois de comprar?", resposta: "Assim que o pagamento é confirmado você recebe um e-mail com o link e a senha. No cartão e no Pix, leva menos de 2 minutos." },
  { pergunta: "Posso parcelar no cartão?", resposta: "Sim, em até 12 vezes. O valor de cada parcela aparece na tela de pagamento antes de você confirmar." },
  { pergunta: "E se eu não gostar?", resposta: "Você tem 7 dias de garantia incondicional. Basta mandar uma mensagem e devolvemos tudo, sem perguntas." },
  { pergunta: "Preciso ter experiência na área?", resposta: "Não. O conteúdo começa do zero e cada passo vem com exemplo pronto para copiar e adaptar ao seu negócio." },
  { pergunta: "Por quanto tempo tenho acesso?", resposta: "O acesso é vitalício, incluindo todas as atualizações que fizermos no futuro." },
];

export default function Demo() {
  return <SanfonaSimples titulo="Perguntas frequentes" subtitulo="Não achou o que procurava? Fale com a gente no WhatsApp." itens={itens} aberta={0} />;
}
