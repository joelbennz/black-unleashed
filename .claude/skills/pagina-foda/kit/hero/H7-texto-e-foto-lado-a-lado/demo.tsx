import { TextoEFoto } from "./componente";

const retrato =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(
    `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 1000'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#6d4aff'/><stop offset='1' stop-color='#12b886'/></linearGradient></defs><rect width='800' height='1000' fill='url(#g)'/><circle cx='400' cy='360' r='130' fill='rgba(255,255,255,.85)'/><path d='M130 1000 C130 700 270 600 400 600 C530 600 670 700 670 1000Z' fill='rgba(255,255,255,.85)'/></svg>`,
  );

export default function Demo() {
  return (
    <main>
      <TextoEFoto
        selo="Mentora de negócios locais"
        titulo="Encha sua agenda de clientes sem depender de indicação"
        subtitulo="Eu ajudo profissionais autônomos a transformar o Instagram em uma máquina previsível de agendamentos."
        cta={{ texto: "Quero agendar minha conversa", href: "#" }}
        provas={["+1.200 alunos", "Nota 4,9 de 5", "Garantia de 7 dias"]}
        foto={{ src: retrato, alt: "Retrato da especialista" }}
      />
      <section className="mx-auto max-w-3xl px-5 py-24 text-center">
        <h2 className="text-3xl font-bold">Próxima seção</h2>
      </section>
    </main>
  );
}
