import { IconiMotion, IconiMotionProvider, type IconName } from "iconimotion";
import { flushSync } from "react-dom";
import { createRoot } from "react-dom/client";
import type { Settings } from "./data";

export type SvgSettings = Pick<Settings, "variant" | "size" | "strokeWidth" | "color">;

const esc = (v: string) => v.replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");

function print(el: Element, depth: number): string {
  const pad = "  ".repeat(depth);
  const attrs = Array.from(el.attributes, (a) => ` ${a.name}="${esc(a.value)}"`).join("");
  const kids = Array.from(el.children);
  if (kids.length === 0) return `${pad}<${el.tagName}${attrs} />`;
  return `${pad}<${el.tagName}${attrs}>\n${kids.map((k) => print(k, depth + 1)).join("\n")}\n${pad}</${el.tagName}>`;
}

/**
 * Turns a rendered icon into plain, static SVG markup: the motion classes,
 * data attributes and CSS variables are replaced by presentation attributes,
 * so it looks the same pasted into Figma, HTML or any other tool.
 */
export function staticSvg(svg: SVGSVGElement, name: string, color: string): string {
  const out = svg.cloneNode(true) as SVGSVGElement;
  for (const a of Array.from(out.attributes)) {
    if (a.name.startsWith("data-") || ["class", "style", "aria-hidden", "focusable", "role"].includes(a.name)) out.removeAttribute(a.name);
  }
  out.setAttribute("stroke", color);

  for (const el of Array.from(out.querySelectorAll("*"))) {
    const cls = (el.getAttribute("class") ?? "").split(/\s+/);
    // Unpainted twins only keep the motion groups' boxes; a static icon doesn't need them.
    const placeholder = el.getAttribute("fill") === "none" && el.getAttribute("stroke") === "none";
    if (cls.includes("im-c") || (placeholder && el.tagName === "path")) {
      el.remove();
      continue;
    }
    if (cls.includes("im-t")) {
      el.setAttribute("fill", color);
      el.setAttribute("fill-opacity", "0.2");
      el.setAttribute("stroke", "none");
    }
    if (cls.includes("im-s") || cls.includes("im-k")) el.setAttribute("fill", color);
    for (const a of ["class", "style", "pathLength", "pathlength", "data-im-last"]) el.removeAttribute(a);
  }

  // Motion groups become plain children.
  for (const g of Array.from(out.querySelectorAll("g:not([mask])"))) {
    g.replaceWith(...Array.from(g.childNodes));
  }

  const mask = out.querySelector("mask");
  if (mask) {
    const id = `${name}-cutout`;
    out.querySelector("[mask]")?.setAttribute("mask", `url(#${id})`);
    mask.setAttribute("id", id);
  }
  return print(out, 0);
}

/** Static SVG for an icon with the given look. Browser only. */
export function iconSvg(name: IconName, s: SvgSettings): string {
  const host = document.createElement("div");
  const root = createRoot(host);
  flushSync(() =>
    root.render(
      <IconiMotionProvider injectStyles={false}>
        <IconiMotion name={name} variant={s.variant} size={s.size} strokeWidth={s.strokeWidth} color={s.color ?? undefined} trigger="none" />
      </IconiMotionProvider>,
    ),
  );
  const svg = host.querySelector("svg");
  const markup = svg ? staticSvg(svg, name, s.color ?? "currentColor") : "";
  root.unmount();
  return markup;
}
