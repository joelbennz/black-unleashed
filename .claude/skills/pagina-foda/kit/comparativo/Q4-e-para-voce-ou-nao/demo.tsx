import { EParaVoce } from "./componente";

export default function Demo() {
  return (
    <EParaVoce
      titulo="Antes de entrar, veja se faz sentido"
      subtitulo="Preferimos dizer não agora a decepcionar você depois."
      tituloSim="É para você se"
      tituloNao="Não é para você se"
      sim={[
        "Você já vende e quer escalar com previsibilidade.",
        "Tem tempo para aplicar o método por 30 minutos ao dia.",
        "Aceita medir resultado com número, não com opinião.",
        "Quer um processo, não uma fórmula mágica.",
      ]}
      nao={[
        "Procura enriquecer sem trabalhar.",
        "Não pretende investir em tráfego pago.",
        "Quer resultado em 48 horas.",
        "Prefere não acompanhar os números do negócio.",
      ]}
    />
  );
}
