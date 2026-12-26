import { Agendamento } from "./componente";

function amanha() { const d = new Date(); d.setDate(d.getDate() + 1); return d; }
const pad = (n: number) => String(n).padStart(2, "0");
const d1 = amanha();
const ocupado = `${d1.getFullYear()}-${pad(d1.getMonth() + 1)}-${pad(d1.getDate())} 10:00`;

export default function Demo() {
  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <Agendamento
        titulo="Agende sua visita"
        servico="Avaliação gratuita no local"
        ocupados={[ocupado]}
        onConfirmar={() => new Promise((r) => setTimeout(r, 500))}
      />
    </div>
  );
}
