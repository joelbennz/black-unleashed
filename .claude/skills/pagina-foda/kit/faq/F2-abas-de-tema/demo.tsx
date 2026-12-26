import { AbasDeTema } from "./componente";

const temas = [
  { nome: "Compra", itens: [
    { pergunta: "Quais formas de pagamento vocês aceitam?", resposta: "Cartão de crédito em até 12 vezes, Pix e boleto bancário." },
    { pergunta: "O pagamento é seguro?", resposta: "Sim. Usamos uma plataforma de pagamento certificada; nós nem vemos os dados do seu cartão." },
    { pergunta: "Posso emitir nota fiscal?", resposta: "Pode. Informe o CNPJ ou CPF na compra e enviamos a nota por e-mail em até 2 dias úteis." },
  ] },
  { nome: "Acesso", itens: [
    { pergunta: "Quando recebo o acesso?", resposta: "Logo após a confirmação do pagamento, por e-mail. No Pix, em poucos minutos." },
    { pergunta: "Funciona no celular?", resposta: "Funciona em qualquer aparelho, com internet. Não precisa instalar nada." },
  ] },
  { nome: "Garantia", itens: [
    { pergunta: "Como funciona a garantia?", resposta: "Você tem 7 dias corridos para pedir o dinheiro de volta, sem precisar explicar o motivo." },
    { pergunta: "Em quanto tempo recebo o reembolso?", resposta: "Pedidos aprovados são devolvidos em até 5 dias úteis, na mesma forma de pagamento." },
  ] },
  { nome: "Suporte", itens: [
    { pergunta: "Como falo com vocês?", resposta: "Pelo WhatsApp ou e-mail, de segunda a sexta, das 9h às 18h. Respondemos no mesmo dia." },
  ] },
];

export default function Demo() {
  return <AbasDeTema titulo="Dúvidas por assunto" subtitulo="Escolha o tema e abra a pergunta." temas={temas} />;
}
