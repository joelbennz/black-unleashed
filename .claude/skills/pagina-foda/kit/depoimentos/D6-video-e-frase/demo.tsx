import { VideoEFrase } from "./componente";

const capa =
  "data:image/svg+xml;utf8," +
  encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b2a8f"/><stop offset="1" stop-color="#0f766e"/></linearGradient></defs><rect width="1280" height="720" fill="url(#g)"/><circle cx="640" cy="300" r="110" fill="rgba(255,255,255,.25)"/><path d="M360 720c0-190 130-290 280-290s280 100 280 290z" fill="rgba(255,255,255,.25)"/></svg>`);

export default function Demo() {
  return (
    <div className="flex min-h-screen items-center py-12">
      <VideoEFrase
        video="data:video/mp4;base64,"
        poster={capa}
        posterAlt="Mariana Costa em frente à clínica"
        frase="Em dois meses dobrei a agenda e parei de depender de indicação."
        nome="Mariana Costa"
        papel="Dona de clínica de estética"
      />
    </div>
  );
}
