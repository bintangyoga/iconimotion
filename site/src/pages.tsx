// Landing pages that search engines and answer engines can link to directly:
// one per category, plus a plain comparison with other React icon sets.
import { ArrowLeftIcon, ArrowRightIcon, IconiMotion, type IconName, iconNames } from "iconimotion";
import { Code, Install } from "./App";
import {
  ALTERNATIVES_INTRO,
  ALTERNATIVES_PATH,
  COMPARE_COLUMNS,
  COMPARE_ROWS,
  PICK_ICONIMOTION,
  PICK_OTHER,
  categoryCopy,
  categoryPath,
} from "./content";
import { CATEGORIES, categoryOf, componentName } from "./data";
import { iconPath } from "./seo";

const cap = (s: string) => `${s[0]?.toUpperCase() ?? ""}${s.slice(1)}`;

function Crumbs({ items }: { items: [string, string | null][] }) {
  return (
    <nav className="crumbs" aria-label="Breadcrumb">
      {items.map(([label, href], i) => (
        <span key={label} className="crumb">
          {i > 0 && <span aria-hidden="true">/</span>}
          {href ? <a href={href}>{label}</a> : <span>{label}</span>}
        </span>
      ))}
    </nav>
  );
}

function OtherCategories({ current }: { current?: string }) {
  return (
    <nav className="chips small cat-links" aria-label="Icon categories">
      {CATEGORIES.filter((c) => c.id !== "all").map((c) => (
        <a key={c.id} href={categoryPath(c.id)} aria-current={c.id === current ? "page" : undefined}>
          {c.id}
          <small>{c.count}</small>
        </a>
      ))}
    </nav>
  );
}

export function CategoryPage({ id }: { id: string }) {
  const copy = categoryCopy(id);
  const names = iconNames.filter((n) => categoryOf(n) === id);
  const sample = names.slice(0, 3).map(componentName);
  return (
    <section className="band landing">
      <div>
        <Crumbs items={[["iconimotion", "/"], ["Icons", "/#icons"], [`${cap(copy.label)} icons`, null]]} />
        <h1>Animated {copy.label} icons for React</h1>
        <p className="lede">
          {names.length} free {copy.label} icons from iconimotion. {copy.blurb} Each one draws in on mount and plays a
          small accent on hover or focus, in outline, duotone and filled, with pure CSS motion. Made for {copy.uses}.
        </p>
        <ul className="grid landing-grid">
          {names.map((n: IconName) => (
            <li key={n}>
              <a className="tile" href={iconPath(n)} aria-label={`${componentName(n)}, animated ${n.replace(/-/g, " ")} icon`}>
                <IconiMotion name={n} size={28} strokeWidth={1.75} />
                <span>{n}</span>
              </a>
            </li>
          ))}
        </ul>
        <div className="landing-split">
          <div>
            <h2>Use them</h2>
            <p>
              Install the package, then import the icons you need from <code>iconimotion/{id}</code>, which loads only
              this category. Unused icons are dropped from your bundle.
            </p>
            <Install />
            <Code
              code={`import { ${sample.join(", ")} } from "iconimotion/${id}";

<${sample[0] ?? "BellIcon"} size={24} />
<${sample[1] ?? sample[0] ?? "BellIcon"} variant="duotone" color="#00a862" />`}
            />
          </div>
          <div>
            <h2>More categories</h2>
            <OtherCategories current={id} />
            <p className="cta">
              <a className="btn" href="/#icons">
                <ArrowLeftIcon size={18} /> All {iconNames.length} icons
              </a>
              <a className="btn" href={ALTERNATIVES_PATH}>
                Compare with Lucide and Heroicons <ArrowRightIcon size={18} />
              </a>
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}

export function AlternativesPage() {
  return (
    <section className="band landing">
      <div>
        <Crumbs items={[["iconimotion", "/"], ["Alternatives", null]]} />
        <h1>iconimotion vs Lucide, Heroicons and lucide-animated</h1>
        <p className="lede">{ALTERNATIVES_INTRO}</p>
        <div className="scroll compare">
          <table>
            <thead>
              <tr>
                <th>
                  <span className="sr-only">Feature</span>
                </th>
                {COMPARE_COLUMNS.map((c) => (
                  <th key={c} scope="col">
                    {c}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {COMPARE_ROWS.map((r) => (
                <tr key={r.label}>
                  <th scope="row">{r.label}</th>
                  {r.cells.map((c, i) => (
                    <td key={COMPARE_COLUMNS[i]}>{c}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="landing-split">
          <div>
            <h2>Pick iconimotion when</h2>
            <ul className="ticks">
              {PICK_ICONIMOTION.map((t) => (
                <li key={t}>{t}</li>
              ))}
            </ul>
          </div>
          <div>
            <h2>Another set may fit better when</h2>
            <ul className="ticks">
              {PICK_OTHER.map((t) => (
                <li key={t}>{t}</li>
              ))}
            </ul>
          </div>
        </div>
        <h2>Use them together</h2>
        <p className="lede small">
          The sets don't clash. Keep your static icons and use iconimotion where motion helps, such as buttons,
          notifications, loading and success states. iconimotion icons sit on a 24 × 24 grid with a 1.75 stroke, and
          strokeWidth is adjustable, so they match other stroke icon sets.
        </p>
        <Install />
        <Code
          code={`import { BellIcon } from "iconimotion";

<button>
  Notifications <BellIcon size={18} />
</button>`}
        />
        <h2>Browse by category</h2>
        <OtherCategories />
      </div>
    </section>
  );
}
