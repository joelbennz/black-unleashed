import { FormularioCurto } from "./componente";

export default function Demo() {
  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <FormularioCurto
        titulo="Receba o guia gratuito"
        campos={[
          { nome: "nome", rotulo: "Seu nome", placeholder: "Maria Souza", autoComplete: "name" },
          { nome: "email", rotulo: "Seu melhor e-mail", tipo: "email", placeholder: "maria@exemplo.com.br", autoComplete: "email" },
          { nome: "telefone", rotulo: "WhatsApp (opcional)", tipo: "tel", placeholder: "(11) 99999-9999", autoComplete: "tel", obrigatorio: false },
        ]}
        textoBotao="Quero receber o guia"
        tituloSucesso="Guia a caminho!"
        mensagemSucesso="Confira sua caixa de entrada nos próximos minutos."
        onSubmit={() => new Promise((r) => setTimeout(r, 900))}
      />
    </div>
  );
}
