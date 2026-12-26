import { BrilhoEBorda } from "./componente";
export default function Demo() {
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-6 p-6 text-center">
      <h2 className="text-balance text-3xl font-bold">Pronto para começar hoje?</h2>
      <BrilhoEBorda texto="Quero garantir minha vaga" href="#" />
    </div>
  );
}
