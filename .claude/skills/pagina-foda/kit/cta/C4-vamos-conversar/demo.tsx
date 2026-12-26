import { VamosConversar } from "./componente";
export default function Demo() {
  return (
    <main>
      <VamosConversar
        titulo="Vamos conversar sobre o seu projeto?"
        email="contato@exemplo.com.br"
        whatsapp="+55 11 99999-9999"
        mensagem="Olá! Vim pela página e quero conversar."
      />
    </main>
  );
}
