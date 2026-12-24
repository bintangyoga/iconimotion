import {
  ArrowLeftIcon,
  ArrowRightIcon,
  CheckIcon,
  CopyIcon,
  DownloadIcon,
  IconiMotion,
  IconiMotionProvider,
  type IconName,
  SearchIcon,
  SlidersIcon,
  SparklesIcon,
  XIcon,
  iconNames,
  icons,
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
import { aliasesOf } from "./aliases";
import { ALTERNATIVES_PATH, categoryCopy, categoryPath } from "./content";
import { AlternativesPage, CategoryPage } from "./pages";
import { type Route, iconPath, metaFor, parseRoute } from "./seo";
import { useSettings } from "./settings";
import { iconSvg } from "./svg";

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

function CopyButton({
  text,
  label = "Copy",
  className = "copy",
  iconSize = 16,
}: { text: string | (() => string); label?: string; className?: string; iconSize?: number }) {
  const { copied, copy } = useCopy();
  const done = copied !== null;
  return (
    <button type="button" className={className} onClick={() => copy(typeof text === "function" ? text() : text)} aria-label={done ? "Copied" : label}>
      {done ? <CheckIcon size={iconSize} trigger="mount" /> : <CopyIcon size={iconSize} />}
      <span>{done ? "Copied" : label}</span>
    </button>
  );
}

export function Code({ code, lang = "tsx" }: { code: string; lang?: string }) {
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
        <a className="brand" href="/" aria-label="iconimotion home">
          <SparklesIcon size={22} trigger={["mount", "hover"]} />
          <span>iconimotion</span>
          <small>v{VERSION}</small>
        </a>
        <nav aria-label="Main">
          <a href="/#icons">Icons</a>
          <a href="/#docs">Docs</a>
          <a href="/#faq">FAQ</a>
          <a href={REPO_URL} className="hide-sm">
            GitHub
          </a>
        </nav>
      </div>
    </header>
  );
}

export function Install() {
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
          <dd>5.7 kB</dd>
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
    if (paused || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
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
        <input type="range" min={0.5} max={3} step={0.25} value={s.strokeWidth} onChange={(e) => set("strokeWidth", +e.target.value)} />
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
        <span className="ctl-label">Entrance easing</span>
        <Segmented label="Entrance easing" options={EASINGS} value={s.easing} onChange={(v) => set("easing", v)} />
      </div>
      <label className="ctl">
        <span className="ctl-label">
          Entrance time <b>{s.duration}ms</b>
        </span>
        <input type="range" min={150} max={1000} step={10} value={s.duration} onChange={(e) => set("duration", +e.target.value)} />
      </label>
    </div>
  );
}

/** The body shared by the detail sheet and the standalone icon page. */
function IconDetail({ name, s, onPick, headingLevel = 2 }: { name: IconName; s: Settings; onPick?: (n: IconName) => void; headingLevel?: 1 | 2 }) {
  const [replay, setReplay] = React.useState(0);
  const [on, setOn] = React.useState(false);
  const [tab, setTab] = React.useState<"component" | "by name" | "svg">("component");
  const [svg, setSvg] = React.useState("");
  const Icon = icons[name];
  const related = iconNames.filter((n) => n !== name && categoryOf(n) === categoryOf(name)).slice(0, 10);
  const look = { variant: s.variant, size: s.size, strokeWidth: s.strokeWidth, color: s.color };
  const lookKey = JSON.stringify(look);
  // SVG markup needs the DOM, so it is built after render, only while its tab is open.
  // It renders through React, which can't flush inside an effect, so it waits a task.
  React.useEffect(() => {
    if (tab !== "svg") return;
    const id = setTimeout(() => setSvg(iconSvg(name, JSON.parse(lookKey))), 0);
    return () => clearTimeout(id);
  }, [tab, name, lookKey]);
  const code = tab === "component" ? jsxSnippet(name, s) : tab === "by name" ? byNameSnippet(name, s) : svg;
  const Heading = headingLevel === 1 ? "h1" : "h2";
  return (
    <>
      <div className="detail-head">
        <Heading id="detail-title">{componentName(name)}</Heading>
        <p className="meta">
          <span className="tag">{categoryOf(name)}</span>
          <span className="tag soft">accent: {Icon.accent}</span>
        </p>
      </div>
      <IconiMotionProvider variant={s.variant} color={s.color ?? undefined} strokeWidth={s.strokeWidth} easing={s.easing} duration={s.duration}>
        <button type="button" className="stage" key={`${name}-${replay}-${s.variant}`} onClick={() => setReplay((r) => r + 1)} aria-label="Replay the entrance">
          <IconiMotion name={name} size={132} trigger={["mount", "hover"]} />
          <span className="stage-hint">Tap to replay</span>
        </button>
        <div className="variants">
          {(["outline", "duotone", "filled"] as const).map((v) => (
            <div key={v} className="variant" data-im-group>
              <IconiMotion name={name} variant={v} size={36} />
              <span>{v}</span>
            </div>
          ))}
        </div>
        <div className="svg-copy">
          <CopyButton className="btn primary" iconSize={18} label="Copy SVG" text={() => iconSvg(name, look)} />
          <p>
            {s.size}px · stroke {s.strokeWidth} · {s.variant} · {s.color ?? "currentColor"}
          </p>
        </div>
        <div className="try">
          <button type="button" className="btn">
            <IconiMotion name={name} size={18} /> Hover me
          </button>
          <button type="button" className="btn" aria-pressed={on} onClick={() => setOn((x) => !x)}>
            <IconiMotion name={name} size={18} active={on} /> {on ? "Active" : "Set active"}
          </button>
          <span className="btn static">
            <IconiMotion name={name} size={18} trigger="loop" /> Loop
          </span>
        </div>
      </IconiMotionProvider>
      <div className="code-tabs" role="tablist" aria-label="Code style">
        {(["component", "by name", "svg"] as const).map((t) => (
          <button key={t} type="button" role="tab" aria-selected={tab === t} onClick={() => setTab(t)}>
            {t}
          </button>
        ))}
      </div>
      <Code code={code} lang={tab === "svg" ? "svg" : "tsx"} />
      {related.length > 0 && (
        <>
          <h3 className="sub">More in {categoryOf(name)}</h3>
          <div className="related">
            {related.map((n) => (
              <a
                key={n}
                href={iconPath(n)}
                aria-label={`${n} icon`}
                onClick={(e) => {
                  if (!onPick || e.metaKey || e.ctrlKey || e.shiftKey) return;
                  e.preventDefault();
                  onPick(n);
                }}
              >
                <IconiMotion name={n} size={24} variant={s.variant} />
              </a>
            ))}
          </div>
        </>
      )}
    </>
  );
}

function Detail({ name, s, onClose, onPick }: { name: IconName | null; s: Settings; onClose: () => void; onPick: (n: IconName) => void }) {
  const ref = React.useRef<HTMLDialogElement>(null);
  React.useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (name && !d.open) d.showModal();
    if (!name && d.open) d.close();
  }, [name]);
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
          <button type="button" className="icon-btn close" onClick={onClose} aria-label="Close">
            <XIcon size={20} />
          </button>
          <p className="esc-hint" aria-hidden="true">
            Press <kbd>Esc</kbd> to close
          </p>
          <IconDetail name={name} s={s} onPick={onPick} />
          <a className="link page-link" href={iconPath(name)}>
            Open the {name} page <ArrowRightIcon size={16} />
          </a>
        </div>
      )}
    </dialog>
  );
}

function Browser({ picked, setPicked }: { picked: IconName | null; setPicked: (n: IconName | null) => void }) {
  const { s, setS, set } = useSettings();
  const [query, setQuery] = React.useState("");
  const [category, setCategory] = React.useState("all");
  const [panel, setPanel] = React.useState(false);
  const search = React.useRef<HTMLInputElement>(null);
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

  const words = query.trim().toLowerCase().replace(/\s+/g, " ");
  const q = words.replace(/ /g, "-");
  const shown = iconNames.filter(
    (n) =>
      (category === "all" || categoryOf(n) === category) &&
      (!q || n.includes(q) || categoryOf(n).includes(q) || aliasesOf(n).some((a) => a.includes(words))),
  );
  const changed = JSON.stringify(s) !== JSON.stringify(DEFAULT_SETTINGS);

  return (
    <section className="browser band" id="icons" aria-labelledby="icons-title">
      <div className="browser-head">
        <h2 id="icons-title">Browse {iconNames.length} icons</h2>
        <p>Hover, tap or focus an icon to see its accent. Pick one for code you can paste.</p>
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
        <button type="button" className="btn customize" aria-expanded={panel} aria-controls="controls" aria-label={changed ? "Customize, settings changed" : "Customize"} onClick={() => setPanel((p) => !p)}>
          <SlidersIcon size={18} active={panel} /> <span className="label">Customize</span>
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
                    <a
                      className="tile"
                      href={iconPath(n)}
                      aria-current={picked === n ? "true" : undefined}
                      onClick={(e) => {
                        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
                        e.preventDefault();
                        setPicked(n);
                      }}
                    >
                      <IconiMotion name={n} />
                      <span>{n}</span>
                    </a>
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

function IconPage({ name }: { name: IconName }) {
  const { s, set } = useSettings();
  const comp = componentName(name);
  const cat = categoryOf(name);
  return (
    <section className="icon-page band">
      <div>
        <nav className="crumbs" aria-label="Breadcrumb">
          <a href="/">iconimotion</a>
          <span aria-hidden="true">/</span>
          <a href={categoryPath(cat)}>{categoryCopy(cat).label} icons</a>
          <span aria-hidden="true">/</span>
          <span>{name}</span>
        </nav>
        <div className="icon-page-grid">
          <div className="icon-page-main">
            <IconDetail name={name} s={s} headingLevel={1} />
          </div>
          <aside className="icon-page-side">
            <p className="lede small">
              {comp} is an animated {name.replace(/-/g, " ")} icon for React from iconimotion's {cat} set. Its strokes
              draw in on mount and it plays a {icons[name].accent} accent on hover or focus, in outline, duotone and
              filled. Use it in {categoryCopy(cat).uses}.
            </p>
            {aliasesOf(name).length > 0 && <p className="aka">Also searched as {aliasesOf(name).join(", ")}.</p>}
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
              <input type="range" min={0.5} max={3} step={0.25} value={s.strokeWidth} onChange={(e) => set("strokeWidth", +e.target.value)} />
            </label>
            <dl className="facts">
              <div><dt>Component</dt><dd><code>{comp}</code></dd></div>
              <div><dt>Name</dt><dd><code>{name}</code></dd></div>
              <div><dt>Category</dt><dd><a href={categoryPath(cat)}>{cat}</a></dd></div>
              <div><dt>Accent</dt><dd>{icons[name].accent}</dd></div>
              <div><dt>Grid</dt><dd>24 × 24</dd></div>
              <div><dt>License</dt><dd>MIT</dd></div>
            </dl>
            <Install />
            <p className="side-links">
              <a className="btn" href={`${iconPath(name)}.svg`} download={`${name}.svg`}>
                <DownloadIcon size={18} /> {name}.svg
              </a>
              <a className="btn" href="/#icons">
                <ArrowLeftIcon size={18} /> All {iconNames.length} icons
              </a>
            </p>
          </aside>
        </div>
      </div>
    </section>
  );
}

function NotFound() {
  return (
    <section className="band notfound">
      <div>
        <IconiMotion name="compass" size={64} trigger={["mount", "loop"]} />
        <h1>This page wandered off</h1>
        <p className="lede">The address may be mistyped, or the icon may have a different name.</p>
        <div className="cta">
          <a className="btn primary" href="/#icons">
            Browse icons <ArrowRightIcon size={18} />
          </a>
          <a className="btn" href="/">
            Home
          </a>
        </div>
      </div>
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
          <p>
            Import from a category such as <code>iconimotion/navigation</code> to load only that group, or from{" "}
            <code>iconimotion</code> for every icon. Inside a button or link, the accent plays when the parent is hovered
            or focused.
          </p>
          <Code
            code={`import { ArrowRightIcon } from "iconimotion/navigation";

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
          <a className="brand" href="/">
            <SparklesIcon size={22} />
            <span>iconimotion</span>
          </a>
          <p>MIT licensed. Made by bintangyoga.</p>
        </div>
        <nav aria-label="Categories" className="foot-cats">
          {CATEGORIES.filter((c) => c.id !== "all").map((c) => (
            <a key={c.id} href={categoryPath(c.id)}>
              {categoryCopy(c.id).label} icons
            </a>
          ))}
        </nav>
        <nav aria-label="Links">
          <a href={ALTERNATIVES_PATH}>vs Lucide and Heroicons</a>
          <a href={REPO_URL}>GitHub</a>
          <a href={NPM_URL}>npm</a>
          <a href={`${REPO_URL}/releases`}>Releases</a>
          <a href={`${REPO_URL}/issues`}>Request an icon</a>
        </nav>
      </div>
    </footer>
  );
}

export function App({ path }: { path: string }) {
  const [route, setRoute] = React.useState<Route>(() => parseRoute(path));
  const [picked, setPickedState] = React.useState<IconName | null>(null);
  const pushed = React.useRef(false);

  const setPicked = React.useCallback((n: IconName | null) => {
    if (n) {
      try {
        if (pushed.current) history.replaceState({ im: n }, "", iconPath(n));
        else history.pushState({ im: n }, "", iconPath(n));
        pushed.current = true;
      } catch {}
      document.title = metaFor({ kind: "icon", name: n }).title;
    } else {
      if (pushed.current) {
        pushed.current = false;
        try {
          history.back();
        } catch {}
      }
      document.title = metaFor({ kind: "home" }).title;
    }
    setPickedState(n);
  }, []);

  React.useEffect(() => {
    if (route.kind !== "home") return;
    const onPop = () => {
      const r = parseRoute(location.pathname);
      if (r.kind === "icon") {
        pushed.current = true;
        setPickedState(r.name);
      } else if (r.kind === "home") {
        pushed.current = false;
        setPickedState(null);
      } else setRoute(r);
    };
    window.addEventListener("popstate", onPop);
    return () => window.removeEventListener("popstate", onPop);
  }, [route.kind]);

  return (
    <IconiMotionProvider injectStyles={false}>
      <Header />
      <main>
        {route.kind === "home" && (
          <>
            <Hero />
            <Spotlight onPick={setPicked} />
            <Browser picked={picked} setPicked={setPicked} />
            <Docs />
            <Faq />
          </>
        )}
        {route.kind === "icon" && <IconPage name={route.name} />}
        {route.kind === "category" && <CategoryPage id={route.id} />}
        {route.kind === "alternatives" && <AlternativesPage />}
        {route.kind === "404" && <NotFound />}
      </main>
      <Footer />
    </IconiMotionProvider>
  );
}
