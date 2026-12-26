import { FormularioDoBotao } from "./componente";

export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-8 px-4 py-24 text-center">
      <h1 className="max-w-xl text-balance text-4xl font-bold tracking-tight">Sua página de vendas pronta em 5 dias</h1>
      <p className="max-w-md text-pretty text-muted-foreground">Deixe seu contato e a gente responde hoje mesmo, sem compromisso.</p>
      <FormularioDoBotao
        textoBotao="Quero ser chamado"
        titulo="Deixe seus dados"
        campos={[
          { nome: "nome", rotulo: "Nome", autoComplete: "name", placeholder: "Seu nome" },
          { nome: "telefone", rotulo: "WhatsApp", tipo: "tel", autoComplete: "tel", placeholder: "(11) 99999-9999" },
        ]}
        textoEnviar="Enviar contato"
        mensagemEnviado="Recebido! Já já falamos com você."
        onSubmit={() => new Promise((r) => setTimeout(r, 500))}
      />
    </div>
  );
}
