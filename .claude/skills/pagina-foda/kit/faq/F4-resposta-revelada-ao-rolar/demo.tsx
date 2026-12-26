import { RespostaReveladaAoRolar } from "./componente";

const itens = [
  { pergunta: "O que exatamente eu recebo?", resposta: "Uma página de venda completa, pronta para publicar, com textos, imagens e botão de compra já conectado ao seu meio de pagamento." },
  { pergunta: "Em quanto tempo fica pronto?", resposta: "Em até 5 dias úteis depois que você nos manda as informações básicas do seu produto." },
  { pergunta: "Preciso pagar algo além do valor combinado?", resposta: "Só a hospedagem do domínio, que custa cerca de 40 reais por ano e fica no seu nome. Nada de mensalidade escondida." },
  { pergunta: "Posso pedir ajustes depois?", resposta: "Pode. Estão incluídas duas rodadas de ajustes de texto e imagem sem custo extra." },
  { pergunta: "A página funciona bem no celular?", resposta: "Foi pensada primeiro para o celular, onde está a maioria dos seus clientes. Testamos em telas pequenas antes de entregar." },
  { pergunta: "Vocês também cuidam dos anúncios?", resposta: "Sim, como serviço à parte. Podemos conectar a página aos anúncios e acompanhar os números com você toda semana." },
  { pergunta: "E se não gostar do resultado?", resposta: "Você tem 7 dias de garantia. Se não ficar satisfeito, devolvemos o valor pago." },
  { pergunta: "Como começo?", resposta: "Clique no botão desta página e responda quatro perguntas rápidas. Entramos em contato em até um dia útil." },
];

export default function Demo() {
  return (
    <div>
      <div className="flex h-[40vh] items-center justify-center px-6 text-center">
        <p className="text-2xl font-semibold text-muted-foreground">Role para ler as respostas</p>
      </div>
      <RespostaReveladaAoRolar titulo="Tudo o que você quer saber" subtitulo="Respostas diretas, sem rodeio." itens={itens} />
      <div className="h-[40vh]" />
    </div>
  );
}
