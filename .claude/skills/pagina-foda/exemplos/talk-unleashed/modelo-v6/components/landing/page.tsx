import { Hero, type HeroVariant } from "./hero";
import { MotionGuard } from "./motion-guard";
import { LightOnView } from "./light-on-view";
import { Effects, StickyCta, TopBar } from "./interactive";
import { Marquee } from "./marquee";
import { JsonLd } from "./jsonld";
import { Bonus, Close, Compare, Crew, Fit, Footer, Founder, Guarantee, Intro, Needs, Offer, Pain, Questions, Secret, Size, Thesis, Three, TryIt } from "./sections";

export function Landing({ variant }: { variant: HeroVariant }) {
  return (
    <>
      <a
        href="#tamanho"
        className="sr-only z-50 rounded-xl bg-ink px-4 py-3 font-bold text-bg focus:not-sr-only focus:fixed focus:top-4 focus:left-4"
      >
        Pular para o conteúdo
      </a>
      <TopBar />
      <Hero variant={variant} />
      <Marquee />
      <main>
        <Size />
        <Pain />
        <Thesis />
        <Three />
        <Intro />
        <Crew />
        <Secret />
        <Compare />
        <Offer />
        <Bonus />
        <Guarantee />
        <TryIt />
        <Founder />
        <Needs />
        <Fit />
        <Questions />
        <Close />
      </main>
      <Footer />
      <MotionGuard />
      <LightOnView />
      <Effects />
      <StickyCta />
      <JsonLd />
    </>
  );
}
