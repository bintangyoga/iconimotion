import * as React from "react";
import { createRoot } from "react-dom/client";
import {
  BellIcon,
  type EasingPreset,
  type Entrance,
  HeartIcon,
  IconiMotion,
  IconiMotionProvider,
  type IconName,
  type Trigger,
  type Variant,
  SparkleIcon,
  iconNames,
  icons,
} from "iconimotion";
import "./styles.css";

const TRIGGERS: Trigger[] = ["hover", "focus", "mount", "inView", "loop"];
const EASINGS: EasingPreset[] = ["elegant", "smooth", "snappy", "linear"];
const ENTRANCES: Entrance[] = ["draw", "fade", "none"];
const VARIANTS: Variant[] = ["outline", "duotone", "filled"];
const CATEGORIES = ["all", ...Array.from(new Set(iconNames.map((n) => icons[n].category ?? "general"))).sort()];

const SWATCHES = ["#18181b", "#2563eb", "#0d9488", "#e11d48", "#d97706", "#7c3aed"];

const pascal = (n: string) =>
  n
    .split("-")
    .map((p) => p[0]?.toUpperCase() + p.slice(1))
    .join("");

interface State {
  variant: Variant;
  secondaryColor: string;
  useSecondary: boolean;
  secondaryOpacity: number;
  color: string;
  useCurrentColor: boolean;
  size: number;
  strokeWidth: number;
  absoluteStrokeWidth: boolean;
  strokeLinecap: "round" | "butt" | "square";
  fill: boolean;
  fillColor: string;
  duration: number;
  stagger: number;
  easing: EasingPreset;
  entrance: Entrance;
  trigger: Trigger[];
}

const INITIAL: State = {
  variant: "outline",
  secondaryColor: "#2563eb",
  useSecondary: false,
  secondaryOpacity: 0.2,
  color: "#18181b",
  useCurrentColor: true,
  size: 28,
  strokeWidth: 1.75,
  absoluteStrokeWidth: false,
  strokeLinecap: "round",
  fill: false,
  fillColor: "#fda4af",
  duration: 450,
  stagger: 70,
  easing: "elegant",
  entrance: "draw",
  trigger: ["hover", "focus", "mount"],
};

function snippet(name: IconName, s: State): string {
  const props: string[] = [];
  if (s.variant !== "outline") props.push(`variant="${s.variant}"`);
  if (s.variant === "duotone" && s.useSecondary) props.push(`secondaryColor="${s.secondaryColor}"`);
  if (s.variant === "duotone" && s.secondaryOpacity !== 0.2) props.push(`secondaryOpacity={${s.secondaryOpacity}}`);
  if (s.size !== 24) props.push(`size={${s.size}}`);
  if (!s.useCurrentColor) props.push(`color="${s.color}"`);
  if (s.strokeWidth !== 1.75) props.push(`strokeWidth={${s.strokeWidth}}`);
  if (s.absoluteStrokeWidth) props.push("absoluteStrokeWidth");
  if (s.strokeLinecap !== "round") props.push(`strokeLinecap="${s.strokeLinecap}"`);
  if (s.fill) props.push(`fill="${s.fillColor}"`);
  const t = s.trigger;
  if (t.join() !== "hover,focus") props.push(t.length === 1 ? `trigger="${t[0]}"` : `trigger={[${t.map((x) => `"${x}"`).join(", ")}]}`);
  if (s.entrance !== "draw") props.push(`entrance="${s.entrance}"`);
  if (s.duration !== 450) props.push(`duration={${s.duration}}`);
  if (s.stagger !== 70) props.push(`stagger={${s.stagger}}`);
  if (s.easing !== "elegant") props.push(`easing="${s.easing}"`);
  const tag = `${pascal(name)}Icon`;
  const open = props.length > 2 ? `<${tag}\n  ${props.join("\n  ")}\n/>` : `<${tag}${props.length ? ` ${props.join(" ")}` : ""} />`;
  return `import { ${tag} } from "iconimotion";\n\n${open}`;
}

function Field({ label, value, children }: { label: string; value?: React.ReactNode; children: React.ReactNode }) {
  return (
    <div className="field">
      <div className="field-head">
        <span>{label}</span>
        {value !== undefined && <span className="field-value">{value}</span>}
      </div>
      {children}
    </div>
  );
}

function Segmented<T extends string>({ options, value, onChange }: { options: T[]; value: T; onChange: (v: T) => void }) {
  return (
    <div className="segmented">
      {options.map((o) => (
        <button key={o} type="button" data-on={o === value || undefined} onClick={() => onChange(o)}>
          {o}
        </button>
      ))}
    </div>
  );
}

function App() {
  const [s, setS] = React.useState<State>(INITIAL);
  const [selected, setSelected] = React.useState<IconName>("bell");
  const [category, setCategory] = React.useState("all");
  const [query, setQuery] = React.useState("");
  const q = query.trim().toLowerCase();
  const shown = iconNames.filter(
    (n) => (category === "all" || icons[n].category === category) && (!q || n.includes(q)),
  );
  const [replay, setReplay] = React.useState(0);
  const [liked, setLiked] = React.useState(false);
  // Touch screens have no hover, so a tap plays the accent through `active`.
  const [tapped, setTapped] = React.useState<IconName | null>(null);
  const tapTimer = React.useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const tap = (name: IconName) => {
    setSelected(name);
    setTapped(null);
    clearTimeout(tapTimer.current);
    requestAnimationFrame(() => setTapped(name));
    tapTimer.current = setTimeout(() => setTapped(null), s.duration + 100);
  };
  const set = <K extends keyof State>(k: K, v: State[K]) => setS((prev) => ({ ...prev, [k]: v }));
  const toggleTrigger = (t: Trigger) =>
    set("trigger", s.trigger.includes(t) ? s.trigger.filter((x) => x !== t) : [...s.trigger, t]);

  return (
    <div className="page">
      <header className="hero">
        <div className="hero-icons">
          <IconiMotionProvider size={40} strokeWidth={1.5} trigger={["mount", "hover"]} stagger={110}>
            <SparkleIcon delay={0} />
            <BellIcon delay={120} />
            <HeartIcon delay={240} />
          </IconiMotionProvider>
        </div>
        <h1>iconimotion</h1>
        <p>Animated icons for React in outline, duotone and filled. Quiet motion, every detail themeable.</p>
      </header>

      <main className="layout">
        <aside className="panel">
          <Field label="Variant">
            <Segmented options={VARIANTS} value={s.variant} onChange={(v) => set("variant", v)} />
          </Field>
          {s.variant === "duotone" && (
            <>
              <label className="check">
                <input type="checkbox" checked={s.useSecondary} onChange={(e) => set("useSecondary", e.target.checked)} />
                Own tint colour
                <input
                  type="color"
                  value={s.secondaryColor}
                  onChange={(e) => setS((p) => ({ ...p, secondaryColor: e.target.value, useSecondary: true }))}
                  aria-label="Tint colour"
                />
              </label>
              <Field label="Tint opacity" value={`${Math.round(s.secondaryOpacity * 100)}%`}>
                <input
                  type="range"
                  min={0.05}
                  max={0.6}
                  step={0.05}
                  value={s.secondaryOpacity}
                  onChange={(e) => set("secondaryOpacity", +e.target.value)}
                />
              </Field>
            </>
          )}
          <Field label="Colour">
            <div className="swatches">
              <button
                type="button"
                className="swatch current"
                data-on={s.useCurrentColor || undefined}
                onClick={() => set("useCurrentColor", true)}
                aria-label="currentColor"
              >
                Aa
              </button>
              {SWATCHES.map((c) => (
                <button
                  key={c}
                  type="button"
                  className="swatch"
                  style={{ background: c }}
                  data-on={(!s.useCurrentColor && s.color === c) || undefined}
                  onClick={() => setS((p) => ({ ...p, color: c, useCurrentColor: false }))}
                  aria-label={c}
                />
              ))}
              <input
                type="color"
                value={s.color}
                onChange={(e) => setS((p) => ({ ...p, color: e.target.value, useCurrentColor: false }))}
                aria-label="Custom colour"
              />
            </div>
          </Field>
          <Field label="Size" value={`${s.size}px`}>
            <input type="range" min={16} max={64} value={s.size} onChange={(e) => set("size", +e.target.value)} />
          </Field>
          <Field label="Stroke width" value={s.strokeWidth}>
            <input
              type="range"
              min={0.75}
              max={3}
              step={0.25}
              value={s.strokeWidth}
              onChange={(e) => set("strokeWidth", +e.target.value)}
            />
          </Field>
          <label className="check">
            <input type="checkbox" checked={s.absoluteStrokeWidth} onChange={(e) => set("absoluteStrokeWidth", e.target.checked)} />
            Absolute stroke width
          </label>
          <Field label="Line cap">
            <Segmented options={["round", "butt", "square"]} value={s.strokeLinecap} onChange={(v) => set("strokeLinecap", v)} />
          </Field>
          <label className="check">
            <input type="checkbox" checked={s.fill} onChange={(e) => set("fill", e.target.checked)} />
            Fill heart, star, sparkle
            <input type="color" value={s.fillColor} onChange={(e) => set("fillColor", e.target.value)} aria-label="Fill colour" />
          </label>

          <hr />

          <Field label="Trigger">
            <div className="chips">
              {TRIGGERS.map((t) => (
                <button key={t} type="button" data-on={s.trigger.includes(t) || undefined} onClick={() => toggleTrigger(t)}>
                  {t}
                </button>
              ))}
            </div>
          </Field>
          <Field label="Entrance">
            <Segmented options={ENTRANCES} value={s.entrance} onChange={(v) => set("entrance", v)} />
          </Field>
          <Field label="Easing">
            <Segmented options={EASINGS} value={s.easing} onChange={(v) => set("easing", v)} />
          </Field>
          <Field label="Duration" value={`${s.duration}ms`}>
            <input type="range" min={150} max={1000} step={10} value={s.duration} onChange={(e) => set("duration", +e.target.value)} />
          </Field>
          <Field label="Stagger" value={`${s.stagger}ms`}>
            <input type="range" min={0} max={200} step={5} value={s.stagger} onChange={(e) => set("stagger", +e.target.value)} />
          </Field>
          <div className="row">
            <button type="button" className="ghost" onClick={() => setReplay((r) => r + 1)}>
              Replay entrance
            </button>
            <button type="button" className="ghost" onClick={() => setS(INITIAL)}>
              Reset
            </button>
          </div>
        </aside>

        <section className="stage">
          <IconiMotionProvider
            variant={s.variant}
            secondaryColor={s.variant === "duotone" && s.useSecondary ? s.secondaryColor : undefined}
            secondaryOpacity={s.variant === "duotone" ? s.secondaryOpacity : undefined}
            size={s.size}
            color={s.useCurrentColor ? undefined : s.color}
            strokeWidth={s.strokeWidth}
            absoluteStrokeWidth={s.absoluteStrokeWidth}
            strokeLinecap={s.strokeLinecap}
            fill={s.fill ? s.fillColor : undefined}
            duration={s.duration}
            stagger={s.stagger}
            easing={s.easing}
            entrance={s.entrance}
            trigger={s.trigger.length ? s.trigger : "none"}
          >
            <div className="filters">
              <input
                id="icon-search"
                type="search"
                placeholder={`Search ${iconNames.length} icons`}
                value={query}
                onChange={(e) => setQuery(e.target.value)}
              />
              <div className="chips">
                {CATEGORIES.map((c) => (
                  <button key={c} type="button" data-on={c === category || undefined} onClick={() => setCategory(c)}>
                    {c}
                    <small>{c === "all" ? iconNames.length : iconNames.filter((n) => icons[n].category === c).length}</small>
                  </button>
                ))}
              </div>
            </div>
            {shown.length === 0 && <p className="empty">No icon matches “{query}”.</p>}
            <div className="grid" key={`${replay}-${category}-${s.variant}`}>
              {shown.map((name, i) => (
                <button
                  key={name}
                  type="button"
                  className="tile"
                  data-on={name === selected || undefined}
                  onClick={() => tap(name)}
                >
                  <IconiMotion name={name} delay={Math.min(i, 24) * 18} active={tapped === name} />
                  <span>{name}</span>
                </button>
              ))}
            </div>

            <div className="demo-row">
              <button type="button" className="btn">
                Continue <IconiMotion name="arrow-right" size={18} trigger={["hover", "focus"]} />
              </button>
              <button type="button" className="btn soft" onClick={() => setLiked((l) => !l)} aria-pressed={liked}>
                <IconiMotion
                  name="heart"
                  size={18}
                  active={liked}
                  fill={liked ? "#e11d48" : "transparent"}
                  color={liked ? "#e11d48" : undefined}
                />
                {liked ? "Liked" : "Like"}
              </button>
              <span className="btn soft static">
                <IconiMotion name="loader" size={18} trigger="loop" /> Loading
              </span>
            </div>
          </IconiMotionProvider>

          <pre className="code">
            <code>{snippet(selected, s)}</code>
          </pre>
        </section>
      </main>
    </div>
  );
}

const root = document.getElementById("root");
if (root) createRoot(root).render(<App />);
