"use client";

import { useEffect } from "react";

/** Pausa as animações SVG (SMIL) quando o aparelho pede menos movimento. */
export function MotionGuard() {
  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    const apply = () => {
      document.querySelectorAll<SVGSVGElement>("svg").forEach((svg) => {
        if (mq.matches) svg.pauseAnimations?.();
        else svg.unpauseAnimations?.();
      });
    };
    apply();
    mq.addEventListener("change", apply);
    return () => mq.removeEventListener("change", apply);
  }, []);
  return null;
}
