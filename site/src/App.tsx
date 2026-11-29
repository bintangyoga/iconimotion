import {
  ArrowRightIcon,
  CheckIcon,
  CopyIcon,
  IconiMotion,
  IconiMotionProvider,
  type IconName,
  SearchIcon,
  SlidersIcon,
  SparklesIcon,
  XIcon,
  iconNames,
} from "iconimotion";
import * as React from "react";
import {
  CATEGORIES,
  CSS_VARS,
  DEFAULT_SETTINGS,
  EASINGS,
  FAQ,
  NPM_URL,
  PACKAGE_MANAGERS,
  PROPS_TABLE,
  REPO_URL,
  SPOTLIGHT,
  SWATCHES,
  type Settings,
  TRIGGERS,
  VARIANTS,
  VERSION,
  byNameSnippet,
  categoryOf,
  componentName,
  jsxSnippet,
} from "./data";

/* ---------- small pieces ---------- */

function useCopy() {
  const [copied, setCopied] = React.useState<string | null>(null);
  const timer = React.useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const copy = React.useCallback(async (text: string, id = text) => {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand("copy");
      } catch {}
      ta.remove();
    }
    setCopied(id);
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setCopied(null), 1600);
  }, []);
  return { copied, copy };
}

function CopyButton({ text, label = "Copy" }: { text: string; label?: string }) {
  const { copied, copy } = useCopy();
  const done = copied !== null;
  return (
    <button type="button" className="copy" onClick={() => copy(text)} aria-label={done ? "Copied" : label}>
      {done ? <CheckIcon size={16} trigger="mount" /> : <CopyIcon size={16} />}
      <span>{done ? "Copied" : label}</span>
    </button>
  );
}

function Code({ code, lang = "tsx" }: { code: string; lang?: string }) {
  return (
    <div className="code">
      <div className="code-bar">
        <span>{lang}</span>
        <CopyButton text={code} />
      </div>
      <pre>
        <code>{code}</code>
      </pre>
    </div>
  );
}

function Segmented<T extends string>({
  options,
  value,
  onChange,
  label,
}: { options: readonly T[]; value: T; onChange: (v: T) => void; label: string }) {
  return (
    <div className="segmented" role="radiogroup" aria-label={label}>
      {options.map((o) => (
        <button key={o} type="button" role="radio" aria-checked={o === value} onClick={() => onChange(o)}>
          {o}
        </button>
      ))}
    </div>
  );
}

/* ---------- header and hero ---------- */

function Header() {
  return (
    <header className="nav">
      <div className="nav-in">
        <a className="brand" href="#top" aria-label="iconimotion home">
          <SparklesIcon size={22} trigger={["mount", "hover"]} />
          <span>iconimotion</span>
          <small>v{VERSION}</small>
        </a>
        <nav aria-label="Main">
          <a href="#icons">Icons</a>
          <a href="#docs">Docs</a>
          <a href="#faq">FAQ</a>
          <a href={REPO_URL} className="hide-sm">
            GitHub
          </a>
        </nav>
      </div>
    </header>
  );
}

function Install() {
  const [pm, setPm] = React.useState<(typeof PACKAGE_MANAGERS)[number]["id"]>("npm");
  const cmd = PACKAGE_MANAGERS.find((p) => p.id === pm)?.cmd ?? "";
  return (
    <div className="install">
      <div className="install-tabs" role="tablist" aria-label="Package manager">
        {PACKAGE_MANAGERS.map((p) => (
          <button key={p.id} type="button" role="tab" aria-selected={p.id === pm} onClick={() => setPm(p.id)}>
            {p.id}
          </button>
        ))}
      </div>
      <div className="install-cmd">
        <code>
          <span className="prompt">$</span> {cmd}
        </code>
        <CopyButton text={cmd} />
      </div>
    </div>
  );
}

function Hero() {
  return (
    <section className="hero band" id="top">
      <div className="hero-in">
        <div className="hero-copy">
          <h1>Animated icons for React</h1>
          <p className="lede">
            {iconNames.length} icons in outline, duotone and filled. Strokes draw in, one quiet accent plays on hover,
            and colour, size, stroke and timing are yours to set with props, a provider or CSS variables.
          </p>
        </div>
        <div className="hero-side">
          <Install />
          <div className="cta">
            <a className="btn primary" href="#icons">
              Browse icons <ArrowRightIcon size={18} />
            </a>
            <a className="btn" href="#docs">
              Quick start
            </a>
          </div>
        </div>
      </div>
      <dl className="figures">
        <div>
          <dt>Icons</dt>
          <dd>{iconNames.length}</dd>
        </div>
        <div>
          <dt>Variants</dt>
          <dd>3</dd>
        </div>
        <div>
          <dt>Categories</dt>
          <dd>{CATEGORIES.length - 1}</dd>
        </div>
        <div>
          <dt>Per icon, gzipped</dt>
          <dd>4.5 kB</dd>
        </div>
        <div>
          <dt>Animation runtime</dt>
          <dd>None</dd>
        </div>
      </dl>
    </section>
  );
}

/** A wave of accents runs across a full-width band of large icons. */
function Spotlight({ onPick }: { onPick: (n: IconName) => void }) {
  const [tick, setTick] = React.useState(-1);
  const [paused, setPaused] = React.useState(false);
  React.useEffect(() => {
    if (paused || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const id = setInterval(() => setTick((t) => (t + 1) % (SPOTLIGHT.length + 14)), 170);
    return () => clearInterval(id);
  }, [paused]);
  return (
    <section className="spotlight" aria-label="Icon showcase" onPointerEnter={() => setPaused(true)} onPointerLeave={() => setPaused(false)}>
      <IconiMotionProvider size="100%" strokeWidth={1.5} trigger={["mount", "hover", "focus"]} stagger={90} color="#fff">
        <div className="spot-grid">
          {SPOTLIGHT.map((n, i) => (
            <button key={n} type="button" className="spot" onClick={() => onPick(n)} aria-label={`${n} icon`}>
              <IconiMotion name={n} delay={i * 45} active={tick - i >= 0 && tick - i < 3} variant={i % 5 === 2 ? "filled" : i % 5 === 4 ? "duotone" : "outline"} />
              <span>{n}</span>
            </button>
          ))}
        </div>
      </IconiMotionProvider>
    </section>
  );
}

/* ---------- icon browser ---------- */

function Controls({ s, set }: { s: Settings; set: <K extends keyof Settings>(k: K, v: Settings[K]) => void }) {
  const toggleTrigger = (t: (typeof TRIGGERS)[number]) =>
    set("trigger", s.trigger.includes(t) ? s.trigger.filter((x) => x !== t) : [...s.trigger, t]);
  return (
    <div className="controls">
      <div className="ctl">
        <span className="ctl-label">Variant</span>
        <Segmented label="Variant" options={VARIANTS} value={s.variant} onChange={(v) => set("variant", v)} />
      </div>
      <div className="ctl">
        <span className="ctl-label">Colour</span>
        <div className="swatches">
          <button type="button" className="swatch auto" aria-pressed={s.color === null} onClick={() => set("color", null)} aria-label="Text colour">
            Aa
          </button>
          {SWATCHES.map((c) => (
            <button key={c} type="button" className="swatch" style={{ background: c }} aria-pressed={s.color === c} onClick={() => set("color", c)} aria-label={c} />
          ))}
          <label className="swatch pick" aria-label="Custom colour">
            <input type="color" value={s.color ?? "#00a862"} onChange={(e) => set("color", e.target.value)} />
          </label>
        </div>
      </div>
      <label className="ctl">
        <span className="ctl-label">
          Size <b>{s.size}px</b>
        </span>
        <input type="range" min={16} max={48} value={s.size} onChange={(e) => set("size", +e.target.value)} />
      </label>
      <label className="ctl">
        <span className="ctl-label">
          Stroke <b>{s.strokeWidth}</b>
        </span>
        <input type="range" min={0.75} max={3} step={0.25} value={s.strokeWidth} onChange={(e) => set("strokeWidth", +e.target.value)} />
      </label>
      <div className="ctl">
        <span className="ctl-label">Plays on</span>
        <div className="chips small">
          {TRIGGERS.map((t) => (
            <button key={t} type="button" aria-pressed={s.trigger.includes(t)} onClick={() => toggleTrigger(t)}>
              {t}
            </button>
          ))}
        </div>
      </div>
      <div className="ctl">
        <span className="ctl-label">Easing</span>
        <Segmented label="Easing" options={EASINGS} value={s.easing} onChange={(v) => set("easing", v)} />
      </div>
      <label className="ctl">
        <span className="ctl-label">
          Duration <b>{s.duration}ms</b>
        </span>
        <input type="range" min={150} max={1000} step={10} value={s.duration} onChange={(e) => set("duration", +e.target.value)} />
      </label>
    </div>
  );
}

function Detail({
  name,
  s,
  onClose,
  onPick,
}: { name: IconName | null; s: Settings; onClose: () => void; onPick: (n: IconName) => void }) {
  const ref = React.useRef<HTMLDialogElement>(null);
  const svg = React.useRef<SVGSVGElement>(null);
  const [replay, setReplay] = React.useState(0);
  const [on, setOn] = React.useState(false);
  const [tab, setTab] = React.useState<"component" | "by name">("component");
  const [accent, setAccent] = React.useState("");

  React.useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (name && !d.open) d.showModal();
    if (!name && d.open) d.close();
  }, [name]);
  React.useEffect(() => {
    setAccent(svg.current?.getAttribute("data-im-accent") ?? "");
  }, [name, replay]);

  const shown = name ?? "bell";
  const related = iconNames.filter((n) => n !== shown && categoryOf(n) === categoryOf(shown)).slice(0, 10);
  const code = tab === "component" ? jsxSnippet(shown, s) : byNameSnippet(shown, s);
  const provider = {
    variant: s.variant,
    color: s.color ?? undefined,
    strokeWidth: s.strokeWidth,
    easing: s.easing,
    duration: s.duration,
  };

  return (
    <dialog
      ref={ref}
      className="sheet"
      aria-labelledby="detail-title"
      onClose={onClose}
      onClick={(e) => {
        if (e.target === ref.current) onClose();
      }}
    >
      {name && (
        <div className="sheet-in">
          <div className="sheet-head">
            <div>
              <h2 id="detail-title">{componentName(shown)}</h2>
              <p className="meta">
                <span className="tag">{categoryOf(shown)}</span>
                {accent && <span className="tag soft">accent: {accent}</span>}
              </p>
            </div>
            <button type="button" className="icon-btn" onClick={onClose} aria-label="Close">
              <XIcon size={20} />
            </button>
          </div>

          <IconiMotionProvider {...provider}>
            <button
              type="button"
              className="stage"
              key={`${shown}-${replay}-${s.variant}`}
              onClick={() => setReplay((r) => r + 1)}
              aria-label="Replay the entrance"
            >
              <IconiMotion ref={svg} name={shown} size={132} trigger={["mount", "hover"]} />
              <span className="stage-hint">Tap to replay</span>
            </button>

            <div className="variants">
              {(["outline", "duotone", "filled"] as const).map((v) => (
                <div key={v} className="variant" data-im-group>
                  <IconiMotion name={shown} variant={v} size={36} />
                  <span>{v}</span>
                </div>
              ))}
            </div>

            <div className="try">
              <button type="button" className="btn">
                <IconiMotion name={shown} size={18} /> Hover me
              </button>
              <button type="button" className="btn" aria-pressed={on} onClick={() => setOn((x) => !x)}>
                <IconiMotion name={shown} size={18} active={on} /> {on ? "Active" : "Set active"}
              </button>
              <span className="btn static">
                <IconiMotion name={shown} size={18} trigger="loop" /> Loop
              </span>
            </div>
          </IconiMotionProvider>

          <div className="code-tabs" role="tablist" aria-label="Code style">
            {(["component", "by name"] as const).map((t) => (
              <button key={t} type="button" role="tab" aria-selected={tab === t} onClick={() => setTab(t)}>
                {t}
              </button>
            ))}
          </div>
          <Code code={code} />

          {related.length > 0 && (
            <>
              <h3 className="sub">More in {categoryOf(shown)}</h3>
              <div className="related">
                {related.map((n) => (
                  <button key={n} type="button" onClick={() => onPick(n)} aria-label={n}>
                    <IconiMotion name={n} size={24} variant={s.variant} />
                  </button>
                ))}
              </div>
            </>
          )}
        </div>
      )}
    </dialog>
  );
}

function Browser({ picked, setPicked }: { picked: IconName | null; setPicked: (n: IconName | null) => void }) {
  const [s, setS] = React.useState<Settings>(DEFAULT_SETTINGS);
  const [query, setQuery] = React.useState("");
  const [category, setCategory] = React.useState("all");
  const [panel, setPanel] = React.useState(false);
  const search = React.useRef<HTMLInputElement>(null);
  const set = React.useCallback(<K extends keyof Settings>(k: K, v: Settings[K]) => setS((p) => ({ ...p, [k]: v })), []);

  React.useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const el = e.target as HTMLElement | null;
      if (e.key === "/" && !(el && /INPUT|TEXTAREA|SELECT/.test(el.tagName))) {
        e.preventDefault();
        search.current?.focus();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  const q = query.trim().toLowerCase().replace(/\s+/g, "-");
  const shown = iconNames.filter(
    (n) => (category === "all" || categoryOf(n) === category) && (!q || n.includes(q) || categoryOf(n).includes(q)),
  );
  const changed = JSON.stringify(s) !== JSON.stringify(DEFAULT_SETTINGS);

  return (
    <section className="browser band" id="icons" aria-labelledby="icons-title">
      <div className="browser-head">
        <h2 id="icons-title">Browse {iconNames.length} icons</h2>
        <p>Hover or focus an icon to see its accent. Pick one for code you can paste.</p>
      </div>

      <div className="toolbar">
        <div className="search">
          <SearchIcon size={18} />
          <input
            ref={search}
            id="icon-search"
            type="search"
            placeholder="Search icons"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            aria-label="Search icons"
            autoComplete="off"
          />
          <kbd className="hide-sm">/</kbd>
        </div>
        <Segmented label="Variant" options={VARIANTS} value={s.variant} onChange={(v) => set("variant", v)} />
        <button type="button" className="btn customize" aria-expanded={panel} aria-controls="controls" onClick={() => setPanel((p) => !p)}>
          <SlidersIcon size={18} active={panel} /> Customize
          {changed && <i className="dot" aria-label="changed" />}
        </button>
      </div>

      <div className="chips cats" role="tablist" aria-label="Category">
        {CATEGORIES.map((c) => (
          <button key={c.id} type="button" role="tab" aria-selected={c.id === category} onClick={() => setCategory(c.id)}>
            {c.id}
            <small>{c.count}</small>
          </button>
        ))}
      </div>

      <div className="browser-body" data-panel={panel || undefined}>
        <aside id="controls" className="panel" hidden={!panel}>
          <div className="panel-head">
            <h3>Customize</h3>
            <button type="button" className="link" onClick={() => setS(DEFAULT_SETTINGS)} disabled={!changed}>
              Reset
            </button>
          </div>
          <Controls s={s} set={set} />
        </aside>

        <IconiMotionProvider
          variant={s.variant}
          size={s.size}
          strokeWidth={s.strokeWidth}
          color={s.color ?? undefined}
          easing={s.easing}
          duration={s.duration}
          trigger={s.trigger.length ? s.trigger : "none"}
        >
          <div className="results">
            <p className="count" aria-live="polite">
              {shown.length === iconNames.length ? `${shown.length} icons` : `${shown.length} of ${iconNames.length} icons`}
            </p>
            {shown.length === 0 ? (
              <div className="empty">
                <IconiMotion name="search" size={40} trigger="mount" />
                <p>No icon matches “{query}”. Try a shorter word, or ask for it on GitHub.</p>
                <button type="button" className="btn" onClick={() => (setQuery(""), setCategory("all"))}>
                  Clear search
                </button>
              </div>
            ) : (
              <ul className="grid">
                {shown.map((n) => (
                  <li key={n}>
                    <button type="button" className="tile" aria-pressed={picked === n} onClick={() => setPicked(n)}>
                      <IconiMotion name={n} />
                      <span>{n}</span>
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </IconiMotionProvider>
      </div>

      <Detail name={picked} s={s} onClose={() => setPicked(null)} onPick={setPicked} />
    </section>
  );
}

/* ---------- docs ---------- */

function Docs() {
  return (
    <section className="docs band" id="docs" aria-labelledby="docs-title">
      <div className="docs-head">
        <h2 id="docs-title">Quick start</h2>
        <p>
          iconimotion works in any React 18 or 19 app: Vite, Next.js, Remix or Astro. Icons are tree-shakeable, so you
          ship only the ones you import.
        </p>
      </div>
      <ol className="steps">
        <li>
          <h3>Install the package</h3>
          <p>React is a peer dependency, so nothing else comes along.</p>
          <Code lang="bash" code="npm install iconimotion" />
        </li>
        <li>
          <h3>Import an icon</h3>
          <p>Inside a button or link, the accent plays when the parent is hovered or focused.</p>
          <Code
            code={`import { ArrowRightIcon } from "iconimotion";

<button>
  Continue <ArrowRightIcon size={18} />
</button>`}
          />
        </li>
        <li>
          <h3>Theme the whole app</h3>
          <p>Nested providers merge, and props on one icon always win.</p>
          <Code
            code={`import { IconiMotionProvider } from "iconimotion";

<IconiMotionProvider size={20} strokeWidth={1.5}
  variant="duotone" easing="smooth">
  <App />
</IconiMotionProvider>`}
          />
        </li>
      </ol>

      <div className="split">
        <div>
          <h2>Props</h2>
          <p>Every prop can also be set on a provider. Any other SVG prop, such as className or onClick, passes through.</p>
          <div className="scroll">
            <table>
              <thead>
                <tr>
                  <th>Prop</th>
                  <th>Default</th>
                  <th>What it does</th>
                </tr>
              </thead>
              <tbody>
                {PROPS_TABLE.map(([p, d, w]) => (
                  <tr key={p}>
                    <td>
                      <code>{p}</code>
                    </td>
                    <td>{d && <code>{d}</code>}</td>
                    <td>{w}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
        <div>
          <h2>CSS variables</h2>
          <p>Theme without JavaScript, per page, section or state. Tailwind classes win too, since base styles have zero specificity.</p>
          <Code lang="css" code={CSS_VARS} />
          <h2 className="mt">Your own icons</h2>
          <p>Draw on a 24 × 24 grid and get the same props, variants and motion.</p>
          <Code
            code={`import { createIcon } from "iconimotion";

export const RocketIcon = createIcon({
  name: "rocket",
  accent: "lift",
  nodes: [{ d: "M12 3c3 2 4.5 5 4.5 9L12 16.5 7.5 12C7.5 8 9 5 12 3Z" }],
});`}
          />
        </div>
      </div>
    </section>
  );
}

function Faq() {
  return (
    <section className="faq band" id="faq" aria-labelledby="faq-title">
      <div className="faq-in">
        <h2 id="faq-title">Questions</h2>
        <div className="faq-list">
          {FAQ.map((f) => (
            <details key={f.q}>
              <summary>
                {f.q}
                <IconiMotion name="chevron-down" size={18} />
              </summary>
              <p>{f.a}</p>
            </details>
          ))}
        </div>
      </div>
    </section>
  );
}

function Footer() {
  return (
    <footer className="foot band">
      <div className="foot-in">
        <div>
          <a className="brand" href="#top">
            <SparklesIcon size={22} />
            <span>iconimotion</span>
          </a>
          <p>MIT licensed. Made by bintangyoga.</p>
        </div>
        <nav aria-label="Links">
          <a href={REPO_URL}>GitHub</a>
          <a href={NPM_URL}>npm</a>
          <a href={`${REPO_URL}/releases`}>Releases</a>
          <a href={`${REPO_URL}/issues`}>Request an icon</a>
        </nav>
      </div>
    </footer>
  );
}

export function App() {
  const [picked, setPicked] = React.useState<IconName | null>(null);
  return (
    <IconiMotionProvider>
      <Header />
      <main>
        <Hero />
        <Spotlight onPick={setPicked} />
        <Browser picked={picked} setPicked={setPicked} />
        <Docs />
        <Faq />
      </main>
      <Footer />
    </IconiMotionProvider>
  );
}
