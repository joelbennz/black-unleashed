import { cn } from "@/lib/utils";

/**
 * Peças do sistema da apresentação: ícones de traço (grade 48), nós com brilho,
 * palavra em degradê e etiquetas. Os desenhos vêm da própria apresentação.
 */

export const C = {
  orange: "#FFAB49",
  pink: "#FF1A8C",
  rose: "#FF7AD2",
  blue: "#6E87FF",
  lilac: "#C98BFF",
  mint: "#3DDC97",
  green: "#25D366",
  white: "#FFFFFF",
} as const;

export type DeckIconName =
  | "chat"
  | "bulb"
  | "clock"
  | "brain"
  | "image"
  | "people"
  | "globe"
  | "person"
  | "instagram"
  | "whatsapp"
  | "cart"
  | "search"
  | "mic"
  | "robot"
  | "check"
  | "trend"
  | "briefcase"
  | "calendar"
  | "mail"
  | "grid"
  | "wave"
  | "plus"
  | "map"
  | "box"
  | "sun"
  | "heart"
  | "shield"
  | "eye"
  | "lock"
  | "key"
  | "x"
  | "inbox"
  | "repeat"
  | "sparkle"
  | "chat-check"
  | "kanban"
  | "play"
  | "volume"
  | "ticket";

/** O desenho de cada ícone (traço 2.8, grade 48). `fill` pinta os pontos sólidos. */
export function IconPaths({ name, fill }: { name: DeckIconName; fill: string }) {
  switch (name) {
    case "chat":
      return <path d="M8 9h32a4 4 0 0 1 4 4v17a4 4 0 0 1-4 4H20l-9 7v-7H8a4 4 0 0 1-4-4V13a4 4 0 0 1 4-4z" />;
    case "chat-check":
      return (
        <>
          <path d="M8 9h32a4 4 0 0 1 4 4v17a4 4 0 0 1-4 4H20l-9 7v-7H8a4 4 0 0 1-4-4V13a4 4 0 0 1 4-4z" />
          <path d="M17 21l5 5 9-9" />
        </>
      );
    case "bulb":
      return (
        <>
          <path d="M24 5a13 13 0 0 0-8 23.3V33h16v-4.7A13 13 0 0 0 24 5z" />
          <path d="M18 38h12M20 43h8" />
        </>
      );
    case "clock":
      return (
        <>
          <circle cx="24" cy="24" r="18" />
          <path d="M24 13v11l8 5" />
        </>
      );
    case "brain":
      return (
        <>
          <path d="M19 8a7 7 0 0 0-7 7 7 7 0 0 0-5 12 7 7 0 0 0 5 11 7 7 0 0 0 12 2V10a7 7 0 0 0-5-2zM29 8a7 7 0 0 1 7 7 7 7 0 0 1 5 12 7 7 0 0 1-5 11 7 7 0 0 1-12 2" />
          <path d="M24 18h-5M24 28h-6M24 18h5M24 28h6" />
        </>
      );
    case "image":
      return (
        <>
          <rect x="5" y="8" width="38" height="32" rx="5" />
          <circle cx="17" cy="19" r="4" />
          <path d="M5 35l12-11 9 8 6-5 11 10" />
        </>
      );
    case "people":
      return (
        <>
          <circle cx="16" cy="16" r="6" />
          <circle cx="33" cy="16" r="6" />
          <path d="M4 40c1-8 6-12 12-12s11 4 12 12M21 40c1-8 6-12 12-12s11 4 12 12" />
        </>
      );
    case "globe":
      return (
        <>
          <circle cx="24" cy="24" r="18" />
          <ellipse cx="24" cy="24" rx="7.5" ry="18" />
          <path d="M6 24h36M9 14h30M9 34h30" />
        </>
      );
    case "person":
      return (
        <>
          <circle cx="24" cy="15" r="8" />
          <path d="M8 42c2-9 9-14 16-14s14 5 16 14" />
        </>
      );
    case "instagram":
      return (
        <>
          <rect x="7" y="7" width="34" height="34" rx="10" />
          <circle cx="24" cy="24" r="8" />
          <circle cx="34" cy="14" r="1.8" fill={fill} stroke="none" />
        </>
      );
    case "whatsapp":
      return (
        <>
          <path d="M24 6a18 18 0 0 0-15.4 27.3L6 42l9-2.4A18 18 0 1 0 24 6z" />
          <path d="M18 17c0 7 6 13 13 13l2-3-4-2-2 2c-2-1-4-3-5-5l2-2-2-4z" />
        </>
      );
    case "cart":
      return (
        <>
          <path d="M4 8h6l5 22h22l4-15H13" />
          <circle cx="18" cy="38" r="3" />
          <circle cx="34" cy="38" r="3" />
        </>
      );
    case "search":
      return (
        <>
          <circle cx="21" cy="21" r="13" />
          <path d="M31 31l11 11" />
        </>
      );
    case "mic":
      return (
        <>
          <rect x="18" y="5" width="12" height="23" rx="6" />
          <path d="M11 21a13 13 0 0 0 26 0M24 34v8M16 42h16" />
        </>
      );
    case "robot":
      return (
        <>
          <rect x="7" y="15" width="34" height="25" rx="8" />
          <circle cx="18" cy="27" r="3.2" fill={fill} stroke="none" />
          <circle cx="30" cy="27" r="3.2" fill={fill} stroke="none" />
          <path d="M24 7v8M3 25v6M45 25v6" />
          <circle cx="24" cy="5.5" r="2.5" />
        </>
      );
    case "check":
      return (
        <>
          <circle cx="24" cy="24" r="18" />
          <path d="M15 24l6 6 12-13" />
        </>
      );
    case "trend":
      return (
        <>
          <path d="M6 40l12-12 8 7 16-17" />
          <path d="M32 18h10v10" />
        </>
      );
    case "briefcase":
      return (
        <>
          <rect x="5" y="15" width="38" height="26" rx="5" />
          <path d="M17 15v-4a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v4M5 27h38" />
        </>
      );
    case "calendar":
      return (
        <>
          <rect x="6" y="10" width="36" height="31" rx="5" />
          <path d="M6 19h36M16 5v9M32 5v9" />
          <circle cx="17" cy="29" r="2.4" fill={fill} stroke="none" />
          <circle cx="31" cy="29" r="2.4" fill={fill} stroke="none" />
        </>
      );
    case "mail":
      return (
        <>
          <rect x="5" y="10" width="38" height="28" rx="5" />
          <path d="M6 13l18 13 18-13" />
        </>
      );
    case "grid":
      return (
        <>
          <rect x="6" y="6" width="36" height="36" rx="5" />
          <path d="M6 18h36M6 30h36M18 6v36M30 6v36" />
        </>
      );
    case "kanban":
      return (
        <>
          <rect x="6" y="6" width="36" height="36" rx="5" />
          <path d="M18 6v36M30 6v36M10 13h4M22 13h4M22 20h4M34 13h4" />
        </>
      );
    case "wave":
      return <path d="M5 24h3M12 17v14M18 10v28M24 15v18M30 6v36M36 14v20M42 21v6" />;
    case "plus":
      return (
        <>
          <rect x="8" y="8" width="32" height="32" rx="8" />
          <path d="M16 24h16M24 16v16" />
        </>
      );
    case "map":
      return (
        <>
          <path d="M5 11l13-5 12 5 13-5v31l-13 5-12-5-13 5z" />
          <path d="M18 6v31M30 11v31" />
        </>
      );
    case "box":
      return (
        <>
          <path d="M5 15l19-9 19 9v19l-19 9-19-9z" />
          <path d="M5 15l19 9 19-9M24 24v19" />
        </>
      );
    case "sun":
      return (
        <>
          <circle cx="24" cy="24" r="7" />
          <path d="M24 4v7M24 37v7M4 24h7M37 24h7M9.9 9.9l5 5M33.1 33.1l5 5M9.9 38.1l5-5M33.1 14.9l5-5" />
        </>
      );
    case "heart":
      return <path d="M24 41S7 31 7 19a9 9 0 0 1 17-4 9 9 0 0 1 17 4c0 12-17 22-17 22z" />;
    case "shield":
      return (
        <>
          <path d="M24 4l16 6v12c0 10-7 17-16 22C15 39 8 32 8 22V10z" />
          <path d="M17 24l5 5 9-10" />
        </>
      );
    case "eye":
      return (
        <>
          <path d="M3 24s8-14 21-14 21 14 21 14-8 14-21 14S3 24 3 24z" />
          <circle cx="24" cy="24" r="6" />
        </>
      );
    case "lock":
      return (
        <>
          <rect x="9" y="21" width="30" height="21" rx="5" />
          <path d="M16 21v-6a8 8 0 0 1 16 0v6" />
        </>
      );
    case "key":
      return (
        <>
          <circle cx="15" cy="24" r="8" />
          <path d="M23 24h19M36 24v6M42 24v5" />
        </>
      );
    case "x":
      return <path d="M15 15l18 18M33 15L15 33" />;
    case "inbox":
      return (
        <>
          <path d="M5 27l6-16h26l6 16v11a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" />
          <path d="M5 27h11l3 5h10l3-5h11" />
        </>
      );
    case "repeat":
      return (
        <>
          <path d="M8 22a16 16 0 0 1 28-9M40 26a16 16 0 0 1-28 9" />
          <path d="M37 5v8h-8M11 43v-8h8" />
        </>
      );
    case "sparkle":
      return <path d="M24 5c1.6 9.5 6.5 14.4 16 16-9.5 1.6-14.4 6.5-16 16-1.6-9.5-6.5-14.4-16-16 9.5-1.6 14.4-6.5 16-16z" />;
    case "play":
      return <path d="M17 11l20 13-20 13z" fill={fill} />;
    case "volume":
      return (
        <>
          <path d="M6 19v10h7l12 9V10l-12 9z" />
          <path d="M32 17a9 9 0 0 1 0 14M37 12a16 16 0 0 1 0 24" />
        </>
      );
    case "ticket":
      return (
        <>
          <path d="M5 14a4 4 0 0 1 4-4h30a4 4 0 0 1 4 4v5a5 5 0 0 0 0 10v5a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4v-5a5 5 0 0 0 0-10z" />
          <path d="M18 10v28" strokeDasharray="3 4" />
        </>
      );
  }
}

export function DeckIcon({
  name,
  color = C.rose,
  className,
  title,
}: {
  name: DeckIconName;
  color?: string;
  className?: string;
  title?: string;
}) {
  return (
    <svg
      viewBox="0 0 48 48"
      fill="none"
      stroke={color}
      strokeWidth="2.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={cn("shrink-0", className)}
      role={title ? "img" : undefined}
      aria-label={title}
      aria-hidden={title ? undefined : true}
    >
      <IconPaths name={name} fill={color} />
    </svg>
  );
}

/** O nó do deck: círculo escuro, contorno e um brilho que respira atrás. */
export function Node({
  icon,
  color = C.rose,
  size = 64,
  ring = false,
  delay = 0,
  className,
  ripple,
}: {
  icon: DeckIconName;
  color?: string;
  size?: number;
  ring?: boolean;
  delay?: number;
  className?: string;
  ripple?: boolean;
}) {
  return (
    <span aria-hidden className={cn("relative grid shrink-0 place-items-center", className)} style={{ width: size, height: size }}>
      <span
        className="node-glow pointer-events-none absolute rounded-full"
        style={{
          inset: -size * 0.45,
          background: `radial-gradient(circle, ${color}66 0%, transparent 62%)`,
          ["--d" as string]: `${-delay}s`,
        }}
      />
      {ripple && <span className="ripple pointer-events-none absolute inset-0 rounded-full border-2" style={{ borderColor: color }} />}
      <span
        className="relative grid size-full place-items-center rounded-full"
        style={{ background: ring ? "#1C1420" : "#14121F", border: `${ring ? 3 : 2}px solid ${ring ? color : "#4A2A44"}` }}
      >
        <DeckIcon name={icon} color={color} className="size-[52%]" />
      </span>
    </span>
  );
}

/** A palavra-chave do título, no degradê do deck. */
export function G({ children }: { children: React.ReactNode }) {
  return <span className="grad-word">{children}</span>;
}

/** Etiqueta em caixa alta, como "O QUE VOCÊ VAI VER". */
export function Pill({ children, className, color }: { children: React.ReactNode; className?: string; color?: string }) {
  return (
    <span
      className={cn(
        "inline-flex items-center gap-2 rounded-full border border-line-2 bg-panel-2 px-4 py-2 text-[12px] font-extrabold tracking-[0.18em] uppercase sm:text-[13px]",
        className,
      )}
      style={{ color: color ?? "#FFB3D9" }}
    >
      {children}
    </span>
  );
}
