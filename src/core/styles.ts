import { ACCENTS, SMOOTH, type AccentSpec } from "./accents";
import { GROUP_SELECTOR } from "./play";

/** Default easing: a long, soft ease-out. Starts with intent, lands gently. */
export const EASINGS = {
  elegant: "cubic-bezier(0.16, 1, 0.3, 1)",
  smooth: "cubic-bezier(0.65, 0, 0.35, 1)",
  snappy: "cubic-bezier(0.32, 0.72, 0, 1)",
  linear: "linear",
} as const;

export const DEFAULTS = {
  size: 24,
  strokeWidth: 1.75,
  duration: 450,
  stagger: 70,
} as const;

// Public variables resolve once per icon into short private ones, so the
// fallbacks are written a single time.
const D = "var(--_imd)";
const AD = "var(--_imad)";
const E = "var(--_ime)";
const DL = "var(--_imdl)";
const ST = "var(--_imst)";
const RESOLVE = `--_imd:var(--im-duration,${DEFAULTS.duration}ms);--_imad:var(--im-accent-duration,var(--_imn,600ms));--_ime:var(--im-easing,${EASINGS.elegant});--_imdl:var(--im-delay,0ms);--_imst:var(--im-stagger,${DEFAULTS.stagger}ms);`;

/** Share of a `loop` cycle spent moving; the rest is a calm pause. */
const LOOP_MOTION_SHARE = 0.4;
/** A loop cycle lasts this many accent durations. */
const LOOP_LENGTH = 2.5;
/** A continuous spin at an even speed: 900 ms a turn, or two accent durations when that is set. */
const TURN_LENGTH = 2;

const GROUP = `:where(${GROUP_SELECTOR})`;

const keyframes = (name: string, frames: Record<number, string>) =>
  `@keyframes ${name}{${Object.entries(frames)
    .map(([offset, decl]) => `${offset}%{${decl}}`)
    .join("")}}`;

const loopFrames = (spec: AccentSpec) => {
  if (spec.loop === "continuous") return spec.frames;
  const out: Record<number, string> = {};
  let last = "";
  for (const [offset, decl] of Object.entries(spec.frames)) {
    out[Math.round(Number(offset) * LOOP_MOTION_SHARE * 100) / 100] = decl;
    last = decl;
  }
  out[100] = last;
  return out;
};

const hover = (target: string) => [`.im[data-im-hover]:hover ${target}`, `${GROUP}:hover .im[data-im-hover] ${target}`];
const focus = (target: string) => [
  `.im[data-im-focus]:focus-visible ${target}`,
  `${GROUP}:focus-visible .im[data-im-focus] ${target}`,
];
const active = (target: string) => [`.im[data-im-active] ${target}`];
// Set by `play()`: keeps an accent running to its end after the pointer or focus has left.
const playing = (target: string) => [`.im[data-im-play] ${target}`];

function accentRules(): string {
  let css = "";
  for (const [name, spec] of Object.entries(ACCENTS) as [string, AccentSpec][]) {
    const vars = [`--_imn:${spec.ms}ms`];
    if (name === "none" || name === "redraw") {
      vars.push("--_imk:none", "--_imkl:none");
    } else {
      css += keyframes(`im-${name}`, spec.frames);
      vars.push(`--_imk:im-${name}`);
      if (spec.loop === "continuous") {
        vars.push(`--_imkl:im-${name}`, "--_imlt:linear", `--_iml:calc(var(--im-accent-duration,450ms)*${TURN_LENGTH})`);
      } else {
        css += keyframes(`im-${name}-loop`, loopFrames(spec));
        vars.push(`--_imkl:im-${name}-loop`);
      }
    }
    if (spec.easing) vars.push(`--_imt:${spec.easing}`);
    if (spec.origin) vars.push(`--_imo:${spec.origin}`);
    if (spec.box) vars.push(`--_imb:${spec.box}`);
    css += `.im[data-im-accent="${name}"]{${vars.join(";")}}`;
  }

  // Each leg between two stops gets this easing, so it has to be slow at both ends.
  const T = `var(--_imt,${SMOOTH})`;
  const LOOP = `var(--_iml,calc(${AD}*${LOOP_LENGTH}))`;
  const plays = (target: string) => [...focus(target), ...active(target), ...playing(target)];

  const accentAnim = `{animation:var(--_imk) ${AD} ${T}}`;
  css += `@media (hover:hover){${hover(".im-a").join(",")}${accentAnim}}`;
  css += plays(".im-a").join(",") + accentAnim;
  css += `.im[data-im-loop] .im-a{animation:var(--_imkl) ${LOOP} var(--_imlt,${T}) infinite}`;

  // Redraw: the accent strokes wipe away and draw themselves in again. In
  // `filled`, solid shapes have no stroke to draw, so they dim in the same order.
  const r = '[data-im-accent="redraw"]';
  const redraw = (sels: string[]) => sels.map((s) => s.replace(".im[", `.im${r}:not([data-im-enter])[`)).join(",");
  for (const [target, name] of [
    [".im-a .im-p", "im-redraw"],
    [".im-a .im-s", "im-resolid"],
  ] as const) {
    const dash = name === "im-redraw" ? "stroke-dasharray:1;" : "";
    const anim = `{${dash}animation:${name} ${AD} ${T} calc(var(--im-j,0)*60ms) both}`;
    css += `@media (hover:hover){${redraw(hover(target))}${anim}}`;
    css += redraw(plays(target)) + anim;
    css += `.im${r}[data-im-loop] ${target}{${dash}animation:${name}-loop ${LOOP} ${T} calc(var(--im-j,0)*60ms) infinite both}`;
  }
  return css;
}

function reducedRules(x: string): string {
  return (
    `${x} .im-p,${x} .im-s,${x} .im-a,${x} .im-t{animation:none!important}` +
    `${x}[data-im-enter]{animation:im-fade-rm ${D} ease-out both!important}` +
    `${x}[data-im-loop]{animation:im-breathe 1.6s ease-in-out infinite!important}`
  );
}

function buildCss(): string {
  return (
    // Base look. `:where` keeps specificity at zero, so a host's own classes
    // (Tailwind `w-5`, `stroke-rose-500`, ...) always win.
    `:where(.im){${RESOLVE}width:var(--im-size,${DEFAULTS.size}px);height:var(--im-size,${DEFAULTS.size}px);display:inline-block;flex-shrink:0;vertical-align:middle;overflow:visible;fill:none;stroke:var(--im-color,currentColor);stroke-width:var(--im-stroke-width,${DEFAULTS.strokeWidth});stroke-linecap:var(--im-linecap,round);stroke-linejoin:var(--im-linejoin,round)}` +
    ":where(.im .im-f){fill:var(--im-fill,none)}" +
    // Variants: duotone tint, filled bodies, unpainted mask twins, always-filled bits.
    ":where(.im .im-t){fill:var(--im-secondary,var(--im-color,currentColor));fill-opacity:var(--im-secondary-opacity,0.2);stroke:none}" +
    ":where(.im .im-s,.im .im-k){fill:var(--im-color,currentColor)}" +
    ":where(.im .im-c){fill:none;stroke:none}" +
    ":where(.im .im-a){transform-box:var(--_imb,fill-box);transform-origin:var(--_imo,50% 50%)}" +
    ".im[data-im-wait]{opacity:0}" +
    // Entrances.
    "@keyframes im-draw{0%{stroke-dashoffset:1;opacity:0;fill-opacity:0}12%{opacity:1}55%{fill-opacity:0}100%{stroke-dashoffset:0;opacity:1;fill-opacity:1}}" +
    // Offset 2 and 0 both show the whole stroke, so a redraw starts from what is on screen.
    "@keyframes im-redraw{0%{stroke-dashoffset:2}100%{stroke-dashoffset:0}}" +
    "@keyframes im-redraw-loop{0%{stroke-dashoffset:2}40%,100%{stroke-dashoffset:0}}" +
    "@keyframes im-resolid{0%,100%{opacity:1}50%{opacity:0.15}}" +
    "@keyframes im-resolid-loop{0%,40%,100%{opacity:1}20%{opacity:0.15}}" +
    "@keyframes im-fade{0%{opacity:0;transform:scale(0.86)}100%{opacity:1;transform:none}}" +
    "@keyframes im-fade-rm{0%{opacity:0}100%{opacity:1}}" +
    "@keyframes im-breathe{50%{opacity:0.45}}" +
    "@keyframes im-tint{0%{opacity:0}100%{opacity:1}}" +
    `.im[data-im-enter][data-im-entrance="draw"] .im-p{stroke-dasharray:1;animation:im-draw ${D} ${E} calc(${DL} + var(--im-i,0) * ${ST}) both}` +
    // Duotone: the tint settles in once the strokes are mostly drawn.
    `.im[data-im-enter][data-im-entrance="draw"] .im-t{animation:im-tint ${D} ${E} calc(${DL} + ${D} * 0.5 + var(--im-i,0) * ${ST}) both}` +
    `.im[data-im-enter][data-im-entrance="fade"]{transform-origin:center;animation:im-fade ${D} ${E} ${DL} both}` +
    accentRules() +
    // Reduced motion keeps a soft opacity change and drops all movement.
    `@media (prefers-reduced-motion:reduce){${reducedRules('.im:not([data-im-rm="never"])')}}` +
    reducedRules('.im[data-im-rm="always"]')
  );
}

/** The full stylesheet. Also shipped as `iconimotion/styles.css`. */
export const iconimotionCss = buildCss();

export const STYLE_ELEMENT_ID = "iconimotion-styles";

/** Adds the stylesheet to `document.head` once. Safe to call many times and on the server. */
export function injectStyles(nonce?: string): void {
  if (typeof document === "undefined" || document.getElementById(STYLE_ELEMENT_ID)) return;
  const el = document.createElement("style");
  el.id = STYLE_ELEMENT_ID;
  if (nonce) el.nonce = nonce;
  el.textContent = iconimotionCss;
  document.head.appendChild(el);
}
