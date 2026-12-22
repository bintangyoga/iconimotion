/** Interactive parents that trigger hover / focus accents on icons inside them. */
export const GROUP_SELECTOR =
  "a,button,summary,label,[role=button],[role=menuitem],[role=tab],[data-im-group]";

const running = (icon: Element) =>
  typeof icon.getAnimations === "function" &&
  icon
    .getAnimations({ subtree: true })
    .some((a) => a.playState === "running" && (a as CSSAnimation).animationName?.startsWith("im-"));

// `nodeType` instead of `instanceof`, so icons rendered into an iframe work too.
const element = (t: EventTarget | null | undefined) => ((t as Node | null)?.nodeType === 1 ? (t as Element) : null);

const focusVisible = (el: Element) => {
  try {
    return el.matches(":focus-visible");
  } catch {
    return false;
  }
};

/** Plays an icon's accent once, to the end. A motion that is still running is left alone. */
export function play(icon: Element): void {
  if (icon.hasAttribute("data-im-loop")) return;
  if (icon.hasAttribute("data-im-play")) {
    if (running(icon)) return;
    // Left over from a run that never reported its end (hidden icon, reduced motion): restart it.
    icon.removeAttribute("data-im-play");
    icon.getBoundingClientRect();
  }
  icon.setAttribute("data-im-play", "");
}

/** Icons to play when the pointer or focus moves from `from` to `target`, as `:hover` would match them. */
function entered(target: Element | null, from: Element | null, flag: string): Set<Element> {
  const icons = new Set<Element>();
  const icon = `.im[${flag}]`;
  for (let el = target; el && !(from && el.contains(from)); el = el.parentElement) {
    if (el.matches(icon)) icons.add(el);
    if (el.matches(GROUP_SELECTOR)) for (const child of el.querySelectorAll(icon)) icons.add(child);
  }
  return icons;
}

const watched = /* @__PURE__ */ new WeakSet<Document>();

/**
 * One set of listeners per document. CSS alone starts an accent on `:hover`, but
 * drops it the moment the pointer leaves and never plays it on touch screens.
 */
export function watch(doc: Document): void {
  if (watched.has(doc)) return;
  watched.add(doc);
  const inner = (e: Event) => element(e.composedPath()[0]);
  const on = <K extends keyof DocumentEventMap>(type: K, fn: (e: DocumentEventMap[K]) => void) =>
    doc.addEventListener(type, fn, { capture: true, passive: true });

  on("pointerover", (e) => {
    if (e.pointerType !== "touch") entered(inner(e), element(e.relatedTarget), "data-im-hover").forEach(play);
  });
  // A tap, not a scroll that happens to start on an icon (that ends in `pointercancel`).
  on("pointerup", (e) => {
    if (e.pointerType === "touch") entered(inner(e), null, "data-im-hover").forEach(play);
  });
  on("focusin", (e) => {
    const el = inner(e);
    if (el && focusVisible(el)) entered(el, element(e.relatedTarget), "data-im-focus").forEach(play);
  });
  on("animationend", (e) => {
    const icon = inner(e)?.closest(".im[data-im-play]");
    if (icon && !running(icon)) icon.removeAttribute("data-im-play");
  });
}
