import { VariasEtapas } from "./componente";

const etapas = [
  { id: "momento", pergunta: "Em que momento está o seu negócio?", descricao: "Escolha a opção mais próxima.", opcoes: ["Ainda vou começar", "Vendo pouco por mês", "Vendo bem, quero escalar"] },
  { id: "canal", pergunta: "Qual é seu principal canal de vendas hoje?", opcoes: [{ valor: "insta", rotulo: "Instagram" }, { valor: "whats", rotulo: "WhatsApp" }, { valor: "site", rotulo: "Site ou loja virtual" }, { valor: "nenhum", rotulo: "Ainda não vendo online" }] },
  { id: "nome", pergunta: "Como podemos te chamar?", tipo: "texto" as const, placeholder: "Seu nome" },
  { id: "email", pergunta: "Para onde enviamos seu diagnóstico?", tipo: "email" as const, placeholder: "voce@exemplo.com.br" },
];

export default function Demo() {
  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <VariasEtapas
        etapas={etapas}
        tituloResumo="Confira antes de enviar"
        textoEnviar="Receber meu diagnóstico"
        tituloFinal="Diagnóstico a caminho!"
        mensagemFinal="Em instantes ele chega no seu e-mail."
        onConcluir={() => new Promise((r) => setTimeout(r, 600))}
      />
    </div>
  );
}
