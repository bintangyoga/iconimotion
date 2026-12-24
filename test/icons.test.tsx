import { readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { act, cleanup, fireEvent, render } from "@testing-library/react";
import * as React from "react";
import { afterEach, describe, expect, it, vi } from "vitest";
import {
  ACCENT_NAMES,
  ArrowRightIcon,
  BellIcon,
  CheckIcon,
  HeartIcon,
  IconiMotion,
  IconiMotionProvider,
  createIcon,
  iconNames,
  iconimotionCss,
  icons,
} from "../src";

afterEach(cleanup);

// jsdom has no AnimationEvent, so `animationName` would be lost.
if (typeof window.AnimationEvent === "undefined") {
  class AnimationEventPolyfill extends Event {
    animationName: string;
    constructor(type: string, init: AnimationEventInit = {}) {
      super(type, init);
      this.animationName = init.animationName ?? "";
    }
  }
  (window as unknown as { AnimationEvent: unknown }).AnimationEvent = AnimationEventPolyfill;
}

const svgOf = (container: HTMLElement) => container.querySelector("svg") as SVGSVGElement;

/** jsdom's PointerEvent support varies by version, so build the event from a MouseEvent. */
const pointer = (target: Element, type: string, pointerType: string, relatedTarget: Element | null = null) => {
  const event = new MouseEvent(type, { bubbles: true, composed: true, relatedTarget });
  Object.defineProperty(event, "pointerType", { value: pointerType });
  act(() => {
    target.dispatchEvent(event);
  });
};

describe("rendering", () => {
  it("renders every built-in icon with path-only strokes on a 24 grid (outline)", () => {
    for (const name of iconNames) {
      const { container, unmount } = render(<IconiMotion name={name} />);
      const svg = svgOf(container);
      expect(svg.getAttribute("viewBox")).toBe("0 0 24 24");
      expect(svg.querySelectorAll("path").length).toBeGreaterThan(0);
      expect(svg.querySelectorAll("circle,rect,line,polyline,polygon,ellipse").length).toBe(0);
      for (const p of svg.querySelectorAll("path")) expect(p.getAttribute("pathLength")).toBe("1");
      unmount();
    }
  });

  it("keeps the registry and named exports in sync", () => {
    expect(iconNames.length).toBe(Object.keys(icons).length);
    expect(icons["arrow-right"]).toBe(ArrowRightIcon);
    expect(ArrowRightIcon.displayName).toBe("ArrowRightIcon");
    expect(ArrowRightIcon.iconName).toBe("arrow-right");
    expect(ArrowRightIcon.category).toBe("navigation");
    expect(iconNames.length).toBeGreaterThanOrEqual(300);
    for (const name of iconNames) expect(icons[name].category).toBeTruthy();
  });

  it("is decorative by default and labelled when given a title", () => {
    const { container, rerender } = render(<BellIcon />);
    expect(svgOf(container).getAttribute("aria-hidden")).toBe("true");
    rerender(<BellIcon title="Notifications" />);
    const svg = svgOf(container);
    expect(svg.getAttribute("aria-hidden")).toBeNull();
    expect(svg.getAttribute("role")).toBe("img");
    expect(svg.querySelector("title")?.textContent).toBe("Notifications");
  });

  it("returns null and warns for an unknown name", () => {
    const warn = vi.spyOn(console, "warn").mockImplementation(() => {});
    // @ts-expect-error testing a bad name
    const { container } = render(<IconiMotion name="nope" />);
    expect(container.innerHTML).toBe("");
    expect(warn).toHaveBeenCalled();
    warn.mockRestore();
  });

  it("forwards refs and passes through SVG props", () => {
    const ref = React.createRef<SVGSVGElement>();
    const { container } = render(<HeartIcon ref={ref} className="extra" data-testid="h" id="heart" />);
    expect(ref.current).toBe(svgOf(container));
    expect(ref.current?.getAttribute("class")).toBe("im extra");
    expect(ref.current?.id).toBe("heart");
  });
});

describe("customisation", () => {
  it("maps props to CSS variables", () => {
    const { container } = render(
      <BellIcon
        size={32}
        color="tomato"
        strokeWidth={1.25}
        strokeLinecap="square"
        strokeLinejoin="miter"
        fill="pink"
        duration={600}
        accentDuration="0.3s"
        delay={100}
        stagger={40}
        easing="smooth"
      />,
    );
    const s = svgOf(container).style;
    expect(s.getPropertyValue("--im-size")).toBe("32px");
    expect(s.getPropertyValue("--im-color")).toBe("tomato");
    expect(s.getPropertyValue("--im-stroke-width")).toBe("1.25");
    expect(s.getPropertyValue("--im-linecap")).toBe("square");
    expect(s.getPropertyValue("--im-linejoin")).toBe("miter");
    expect(s.getPropertyValue("--im-fill")).toBe("pink");
    expect(s.getPropertyValue("--im-duration")).toBe("600ms");
    expect(s.getPropertyValue("--im-accent-duration")).toBe("0.3s");
    expect(s.getPropertyValue("--im-delay")).toBe("100ms");
    expect(s.getPropertyValue("--im-stagger")).toBe("40ms");
    expect(s.getPropertyValue("--im-easing")).toBe("cubic-bezier(0.65, 0, 0.35, 1)");
    expect(svgOf(container).getAttribute("width")).toBe("32");
  });

  it("sets no variables when nothing is customised, so CSS themes apply", () => {
    const { container } = render(<BellIcon />);
    expect(svgOf(container).getAttribute("style") ?? "").toBe("");
  });

  it("accepts any CSS length and custom easing", () => {
    const { container } = render(<BellIcon size="1.5em" easing="ease-in-out" />);
    const s = svgOf(container).style;
    expect(s.getPropertyValue("--im-size")).toBe("1.5em");
    expect(s.getPropertyValue("--im-easing")).toBe("ease-in-out");
  });

  it("uses non-scaling strokes for absoluteStrokeWidth", () => {
    const { container } = render(<BellIcon absoluteStrokeWidth />);
    for (const p of svgOf(container).querySelectorAll("path")) {
      expect(p.getAttribute("vector-effect")).toBe("non-scaling-stroke");
    }
  });

  it("lets the style prop override generated variables", () => {
    const { container } = render(<BellIcon color="red" style={{ ["--im-color" as string]: "blue" }} />);
    expect(svgOf(container).style.getPropertyValue("--im-color")).toBe("blue");
  });

  it("inherits provider defaults, nested providers merge, props win", () => {
    const { container } = render(
      <IconiMotionProvider size={20} color="navy" trigger="mount">
        <IconiMotionProvider strokeWidth={1}>
          <BellIcon color="gold" />
        </IconiMotionProvider>
      </IconiMotionProvider>,
    );
    const svg = svgOf(container);
    expect(svg.style.getPropertyValue("--im-size")).toBe("20px");
    expect(svg.style.getPropertyValue("--im-stroke-width")).toBe("1");
    expect(svg.style.getPropertyValue("--im-color")).toBe("gold");
    expect(svg.hasAttribute("data-im-enter")).toBe(true);
    expect(svg.hasAttribute("injectStyles")).toBe(false);
  });

  it("supports custom icons with the same system", () => {
    const Rocket = createIcon({ name: "rocket-ship", accent: "lift", nodes: [{ d: "M12 3v18" }] });
    const { container } = render(<Rocket color="teal" />);
    expect(Rocket.displayName).toBe("RocketShipIcon");
    expect(svgOf(container).getAttribute("data-im-accent")).toBe("lift");
  });
});

describe("variants", () => {
  it("renders every icon in duotone and filled", () => {
    for (const variant of ["duotone", "filled"] as const) {
      for (const name of iconNames) {
        const { container, unmount } = render(<IconiMotion name={name} variant={variant} />);
        const svg = svgOf(container);
        expect(svg.getAttribute("data-im-variant")).toBe(variant);
        expect(svg.querySelectorAll("path").length).toBeGreaterThan(0);
        unmount();
      }
    }
    // Renders every icon twice, so it needs more than the default 5 s on CI runners.
  }, 60_000);

  it("leaves outline untouched and unmarked", () => {
    const svg = svgOf(render(<IconiMotion name="wallet" variant="outline" />).container);
    expect(svg.hasAttribute("data-im-variant")).toBe(false);
    expect(svg.querySelector(".im-t,.im-s,mask")).toBeNull();
  });

  it("adds a tint under solid shapes in duotone", () => {
    const svg = svgOf(render(<IconiMotion name="wallet" variant="duotone" />).container);
    const tints = svg.querySelectorAll("path.im-t");
    expect(tints.length).toBeGreaterThan(0);
    // the tint sits right before the stroke with the same outline
    const first = tints[0] as SVGPathElement;
    expect(first.nextElementSibling?.getAttribute("d")).toBe(first.getAttribute("d"));
    expect(svg.querySelectorAll("path.im-p").length).toBeGreaterThan(0);
  });

  it("maps secondary colour and opacity to variables", () => {
    const svg = svgOf(
      render(<IconiMotion name="wallet" variant="duotone" secondaryColor="gold" secondaryOpacity={0.35} />).container,
    );
    expect(svg.style.getPropertyValue("--im-secondary")).toBe("gold");
    expect(svg.style.getPropertyValue("--im-secondary-opacity")).toBe("0.35");
  });

  it("cuts details out of filled shapes with a unique mask per icon", () => {
    const { container } = render(
      <>
        <IconiMotion name="wallet" variant="filled" />
        <IconiMotion name="wallet" variant="filled" />
      </>,
    );
    const svgs = container.querySelectorAll("svg");
    const ids = [...svgs].map((svg) => {
      const mask = svg.querySelector("mask") as SVGMaskElement;
      expect(mask).not.toBeNull();
      expect(svg.querySelector(`g[mask="url(#${mask.id})"]`)).not.toBeNull();
      expect(svg.querySelectorAll("path.im-s").length).toBeGreaterThan(0);
      return mask.id;
    });
    expect(new Set(ids).size).toBe(2);
    for (const id of ids) expect(id).toMatch(/^[\w-]+$/);
  });

  it("skips the mask when nothing needs cutting out", () => {
    const svg = svgOf(render(<HeartIcon variant="filled" />).container);
    expect(svg.querySelector("mask")).toBeNull();
    expect(svg.querySelectorAll("path.im-s").length).toBe(1);
  });

  it("fades filled icons in instead of drawing them", () => {
    const filled = svgOf(render(<CheckIcon variant="filled" trigger="mount" />).container);
    expect(filled.getAttribute("data-im-entrance")).toBe("fade");
    cleanup();
    const duo = svgOf(render(<HeartIcon variant="duotone" trigger="mount" />).container);
    expect(duo.getAttribute("data-im-entrance")).toBe("draw");
  });

  it("takes the variant from the provider, and props win", () => {
    const { container } = render(
      <IconiMotionProvider variant="duotone">
        <BellIcon />
        <HeartIcon variant="filled" />
      </IconiMotionProvider>,
    );
    const [bell, heart] = container.querySelectorAll("svg");
    expect(bell?.getAttribute("data-im-variant")).toBe("duotone");
    expect(heart?.getAttribute("data-im-variant")).toBe("filled");
  });

  it("supports variants on custom icons through node shapes", () => {
    const Badge = createIcon({
      name: "my-badge",
      accent: "pop",
      nodes: [
        { d: "M4 4h16v16H4Z", shape: "solid" },
        { d: "M8 12h8", shape: "cut" },
      ],
    });
    const svg = svgOf(render(<Badge variant="filled" />).container);
    expect(svg.querySelector("mask path.im-p")?.getAttribute("d")).toBe("M8 12h8");
  });
});

describe("motion", () => {
  it("defaults to hover and focus accents", () => {
    const svg = svgOf(render(<ArrowRightIcon />).container);
    expect(svg.hasAttribute("data-im-hover")).toBe(true);
    expect(svg.hasAttribute("data-im-focus")).toBe(true);
    expect(svg.hasAttribute("data-im-enter")).toBe(false);
    expect(svg.getAttribute("data-im-accent")).toBe("nudge-right");
  });

  it("groups accent strokes so they move together", () => {
    const svg = svgOf(render(<IconiMotion name="download" />).container);
    const group = svg.querySelector("g.im-a");
    expect(group?.querySelectorAll("path").length).toBe(2);
    expect(svg.querySelectorAll("g.im-a").length).toBe(1);
  });

  it("wraps the whole icon when no stroke is marked as accent", () => {
    const svg = svgOf(render(<BellIcon />).container);
    expect(svg.querySelector("g.im-a")?.querySelectorAll("path").length).toBe(3);
  });

  it("draws in on mount and clears the flag when the last stroke finishes", () => {
    const svg = svgOf(render(<CheckIcon trigger="mount" />).container);
    expect(svg.getAttribute("data-im-entrance")).toBe("draw");
    expect(svg.hasAttribute("data-im-enter")).toBe(true);
    const last = svg.querySelector("[data-im-last]") as Element;
    act(() => {
      fireEvent.animationEnd(last, { animationName: "im-draw" });
    });
    expect(svg.hasAttribute("data-im-enter")).toBe(false);
  });

  it("supports fade and none entrances", () => {
    const fade = svgOf(render(<BellIcon trigger="mount" entrance="fade" />).container);
    expect(fade.getAttribute("data-im-entrance")).toBe("fade");
    cleanup();
    const none = svgOf(render(<BellIcon trigger="mount" entrance="none" />).container);
    expect(none.hasAttribute("data-im-enter")).toBe(false);
  });

  it("waits for inView and plays when visible (falls back when IntersectionObserver is missing)", () => {
    const svg = svgOf(render(<BellIcon trigger="inView" />).container);
    // jsdom has no IntersectionObserver, so the icon enters straight away.
    expect(svg.hasAttribute("data-im-wait")).toBe(false);
    expect(svg.hasAttribute("data-im-enter")).toBe(true);
  });

  it("uses IntersectionObserver for inView", () => {
    let callback: IntersectionObserverCallback = () => {};
    const observe = vi.fn();
    const disconnect = vi.fn();
    vi.stubGlobal(
      "IntersectionObserver",
      class {
        constructor(cb: IntersectionObserverCallback) {
          callback = cb;
        }
        observe = observe;
        disconnect = disconnect;
      },
    );
    const svg = svgOf(render(<BellIcon trigger="inView" />).container);
    expect(svg.hasAttribute("data-im-wait")).toBe(true);
    act(() => callback([{ isIntersecting: true } as IntersectionObserverEntry], {} as IntersectionObserver));
    expect(svg.hasAttribute("data-im-wait")).toBe(false);
    expect(svg.hasAttribute("data-im-enter")).toBe(true);
    expect(disconnect).toHaveBeenCalled();
    vi.unstubAllGlobals();
  });

  it("plays the accent while active, loops, overrides accents and reduced motion", () => {
    const svg = svgOf(render(<BellIcon active trigger={["loop"]} accent="pulse" reducedMotion="always" />).container);
    expect(svg.hasAttribute("data-im-active")).toBe(true);
    expect(svg.hasAttribute("data-im-loop")).toBe(true);
    expect(svg.hasAttribute("data-im-hover")).toBe(false);
    expect(svg.getAttribute("data-im-accent")).toBe("pulse");
    expect(svg.getAttribute("data-im-rm")).toBe("always");
  });

  it("puts pivot and amplitude on the accent group, in the mask too, and drops them for an override", () => {
    const Clock = createIcon({
      name: "corner-clock",
      accent: "hand",
      pivot: [17.5, 16],
      amplitude: 1.5,
      nodes: [
        { d: "M4 4h16v16H4Z", shape: "solid" },
        { d: "M17.5 14v2h1", shape: "cut", accent: true },
      ],
    });
    const groups = svgOf(render(<Clock variant="filled" />).container).querySelectorAll<SVGGElement>("g.im-a");
    expect(groups.length).toBe(2);
    for (const g of groups) {
      expect(g.style.getPropertyValue("--_imb")).toBe("view-box");
      expect(g.style.getPropertyValue("--_imo")).toBe("17.5px 16px");
      expect(g.style.getPropertyValue("--_ima")).toBe("1.5");
    }
    cleanup();
    const other = svgOf(render(<Clock accent="pulse" />).container).querySelector("g.im-a");
    expect(other?.getAttribute("style") ?? "").toBe("");
  });

  it("splits neighbours with different accent numbers into separate pieces", () => {
    const Bags = createIcon({
      name: "two-bags",
      accent: "swing",
      nodes: [{ d: "M12 3v18" }, { d: "M4 12h4", accent: 1 }, { d: "M4 14h4", accent: 1 }, { d: "M16 12h4", accent: 2 }],
    });
    const groups = svgOf(render(<Bags />).container).querySelectorAll("g.im-a");
    expect([...groups].map((g) => g.querySelectorAll("path").length)).toEqual([2, 1]);
  });

  it("keeps an accent playing after the pointer leaves, until the animation ends", () => {
    const { container } = render(
      <button type="button">
        <BellIcon />
        <HeartIcon trigger="focus" />
      </button>,
    );
    const button = container.querySelector("button") as HTMLButtonElement;
    const [bell, heart] = container.querySelectorAll("svg") as unknown as [SVGSVGElement, SVGSVGElement];
    pointer(button, "pointerover", "mouse");
    expect(bell.hasAttribute("data-im-play")).toBe(true);
    expect(heart.hasAttribute("data-im-play")).toBe(false);
    pointer(button, "pointerout", "mouse");
    expect(bell.hasAttribute("data-im-play")).toBe(true);
    fireEvent.animationEnd(bell.querySelector("g.im-a") as Element, { animationName: "im-swing" });
    expect(bell.hasAttribute("data-im-play")).toBe(false);
  });

  it("does not play again while the pointer moves around inside the same button", () => {
    const { container } = render(
      <button type="button">
        <span>Save</span>
        <BellIcon />
      </button>,
    );
    const button = container.querySelector("button") as HTMLButtonElement;
    pointer(container.querySelector("span") as Element, "pointerover", "mouse", button);
    expect(svgOf(container).hasAttribute("data-im-play")).toBe(false);
  });

  it("plays on tap on touch screens, not when a finger lands to scroll", () => {
    const { container } = render(<BellIcon />);
    const svg = svgOf(container);
    pointer(svg, "pointerover", "touch");
    pointer(svg, "pointerdown", "touch");
    expect(svg.hasAttribute("data-im-play")).toBe(false);
    pointer(svg, "pointerup", "touch");
    expect(svg.hasAttribute("data-im-play")).toBe(true);
  });

  it("leaves looping and untriggered icons alone", () => {
    const { container } = render(
      <button type="button">
        <BellIcon trigger={["hover", "loop"]} />
        <HeartIcon trigger="none" />
      </button>,
    );
    pointer(container.querySelector("button") as Element, "pointerover", "mouse");
    for (const svg of container.querySelectorAll("svg")) expect(svg.hasAttribute("data-im-play")).toBe(false);
  });

  it("finishes the accent of a short-lived active state", () => {
    const { container, rerender } = render(<BellIcon active />);
    rerender(<BellIcon active={false} />);
    expect(svgOf(container).hasAttribute("data-im-active")).toBe(false);
    expect(svgOf(container).hasAttribute("data-im-play")).toBe(true);
  });

  it("injects the stylesheet once", () => {
    render(
      <>
        <BellIcon />
        <HeartIcon />
      </>,
    );
    expect(document.querySelectorAll("#iconimotion-styles").length).toBe(1);
  });
});

describe("stylesheet", () => {
  it("has keyframes for every accent that moves and respects reduced motion", () => {
    for (const k of ["im-draw", "im-fade", "im-swing", "im-spin", "im-beat", "im-nudge-right-loop"]) {
      expect(iconimotionCss).toContain(`@keyframes ${k}{`);
    }
    expect(iconimotionCss).toContain("@media (prefers-reduced-motion:reduce)");
    expect(iconimotionCss).toContain("@media (hover:hover)");
    expect(iconimotionCss).toContain("@keyframes im-tint{");
    expect(iconimotionCss).toContain("--im-secondary-opacity");
  });

  it("gives every accent its own length and lets --im-accent-duration override it", () => {
    for (const name of ACCENT_NAMES) {
      expect(iconimotionCss).toMatch(new RegExp(`\\[data-im-accent="${name}"\\]\\{--_imn:\\d+ms`));
    }
    expect(iconimotionCss).toContain("--_imad:var(--im-accent-duration,var(--_imn,600ms))");
  });

  it("starts and ends every accent at rest, so nothing jumps", () => {
    for (const name of ["swing", "sway", "wiggle", "shake", "beat", "bounce", "fall", "rise", "glow", "open", "press"]) {
      const frames = iconimotionCss.match(new RegExp(`@keyframes im-${name}\\{0%\\{([^}]*)\\}.*?100%\\{([^}]*)\\}\\}`));
      const rest = (s?: string) => s?.replace(/;animation-timing-function:[^;]*/, "");
      expect(rest(frames?.[1])).toBe(frames?.[2]);
    }
    // A redraw starts from the full stroke that is on screen.
    expect(iconimotionCss).toContain("@keyframes im-redraw{0%{stroke-dashoffset:2}100%{stroke-dashoffset:0}}");
  });

  it("moves solid shapes on redraw in filled, where there is no stroke to draw", () => {
    expect(iconimotionCss).toContain("@keyframes im-resolid{");
    const chart = svgOf(render(<IconiMotion name="chart-column" variant="filled" />).container);
    expect(chart.getAttribute("data-im-accent")).toBe("redraw");
    expect(chart.querySelectorAll("g.im-a path.im-s").length).toBeGreaterThan(0);
  });

  it("keeps base styles at zero specificity so host classes win", () => {
    expect(iconimotionCss.startsWith(":where(.im){")).toBe(true);
  });
});

describe("category entry points", () => {
  const dir = join(dirname(fileURLToPath(import.meta.url)), "..", "src", "categories");
  const categories = readdirSync(dir)
    .filter((f) => f.endsWith(".ts"))
    .map((f) => f.slice(0, -3));
  const camel = (s: string) => s.replace(/-(\w)/g, (_, c: string) => c.toUpperCase());

  it("puts every icon in exactly one category, under its own category", async () => {
    const seen = new Map<string, string>();
    for (const cat of categories) {
      const mod = (await import(`../src/categories/${cat}.ts`)) as Record<string, unknown>;
      const map = mod[`${camel(cat)}Icons`] as Record<string, (typeof icons)[keyof typeof icons]>;
      const names = mod[`${camel(cat)}IconNames`] as string[];
      expect(Object.keys(map)).toEqual(names);
      for (const name of names) {
        expect(seen.has(name)).toBe(false);
        seen.set(name, cat);
        expect(map[name]).toBe(icons[name as keyof typeof icons]);
        expect(map[name]?.category).toBe(cat);
      }
    }
    expect(seen.size).toBe(iconNames.length);
  });

  it("keeps the category list in sync with the icons", () => {
    const counts = JSON.parse(readFileSync(join(dir, "list.json"), "utf8")) as Record<string, number>;
    expect(Object.keys(counts).sort()).toEqual([...categories].sort());
    const fromIcons = new Set(iconNames.map((n) => icons[n].category));
    expect([...fromIcons].sort()).toEqual([...categories].sort());
  });
});
