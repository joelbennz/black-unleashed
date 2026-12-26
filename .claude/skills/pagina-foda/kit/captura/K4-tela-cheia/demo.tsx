import { TelaCheia } from "./componente";

const imagem =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 1000' preserveAspectRatio='xMidYMid slice'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#6d4aff'/><stop offset='1' stop-color='#1fd1a5'/></linearGradient></defs><rect width='800' height='1000' fill='url(#g)'/><circle cx='600' cy='220' r='170' fill='rgba(255,255,255,.18)'/><circle cx='180' cy='520' r='120' fill='rgba(255,255,255,.12)'/><rect x='120' y='160' width='420' height='260' rx='28' fill='rgba(255,255,255,.22)'/></svg>`,
  );

export default function Demo() {
  return (
    <TelaCheia
      imagem={imagem}
      alt="Ilustração abstrata em degradê"
      titulo="Descubra o que trava as suas vendas"
      texto="Um diagnóstico gratuito de 15 minutos com quem entende de venda online."
      argumentos={["Sem compromisso e sem cartão", "Plano de ação por escrito", "Resposta em até 1 dia útil"]}
      tituloFormulario="Agende seu diagnóstico"
      campos={[
        { nome: "nome", rotulo: "Nome completo", autoComplete: "name", placeholder: "Maria Souza" },
        { nome: "email", rotulo: "E-mail", tipo: "email", autoComplete: "email", placeholder: "maria@exemplo.com.br" },
        { nome: "telefone", rotulo: "WhatsApp", tipo: "tel", autoComplete: "tel", placeholder: "(11) 99999-9999" },
      ]}
      textoBotao="Quero meu diagnóstico"
      mensagemSucesso="Pedido recebido! Falamos com você em breve."
      onSubmit={() => new Promise((r) => setTimeout(r, 700))}
    />
  );
}
