import { act } from "react";
import { createRoot, hydrateRoot } from "react-dom/client";
import { renderToString } from "react-dom/server";
import { App } from "../site/src/App";
import { headTags, metaFor, parseRoute } from "../site/src/seo";

// Tell React this is a test environment, so act() doesn't warn.
(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

describe("showcase site", () => {
  for (const path of ["/", "/icons/bell", "/icons/wallet", "/categories/sports", "/alternatives", "/nope"]) {
    test(`prerendered ${path} hydrates without a mismatch`, async () => {
      const root = document.createElement("div");
      root.innerHTML = renderToString(<App path={path} />);
      document.body.appendChild(root);
      const errors: unknown[] = [];
      const spy = vi.spyOn(console, "error").mockImplementation((...a) => errors.push(a));
      let app: ReturnType<typeof hydrateRoot> | undefined;
      await act(async () => {
        app = hydrateRoot(root, <App path={path} />, { onRecoverableError: (e) => errors.push(e) });
      });
      spy.mockRestore();
      // Unmount so timers from this page can't update after the test ends.
      act(() => app?.unmount());
      root.remove();
      expect(errors.map(String)).toEqual([]);
    });
  }

  test("routes and head tags", () => {
    expect(parseRoute("/icons/bell.html")).toEqual({ kind: "icon", name: "bell" });
    expect(parseRoute("/icons/not-an-icon").kind).toBe("404");
    expect(parseRoute("/categories/sports")).toEqual({ kind: "category", id: "sports" });
    expect(parseRoute("/categories/nope").kind).toBe("404");
    expect(parseRoute("/alternatives/").kind).toBe("alternatives");
    const head = headTags(metaFor(parseRoute("/icons/bell")));
    expect(head).toContain('<link rel="canonical" href="https://iconimotion.bintangyoga.dev/icons/bell" />');
    expect(head).toContain('"item":"https://iconimotion.bintangyoga.dev/categories/');
    for (const path of ["/categories/sports", "/alternatives"]) {
      const h = headTags(metaFor(parseRoute(path)));
      expect(h).toContain(`<link rel="canonical" href="https://iconimotion.bintangyoga.dev${path}" />`);
      for (const m of h.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/g)) expect(() => JSON.parse(m[1] ?? "")).not.toThrow();
    }
    for (const m of head.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/g)) expect(() => JSON.parse(m[1] ?? "")).not.toThrow();
  });

  test("icon pages name their SVG file, its license and search aliases", () => {
    const blocks = metaFor(parseRoute("/icons/bell")).jsonLd as Record<string, unknown>[];
    const image = blocks.find((b) => b["@type"] === "ImageObject");
    expect(image).toMatchObject({
      contentUrl: "https://iconimotion.bintangyoga.dev/icons/bell.svg",
      license: "https://opensource.org/licenses/MIT",
    });
    expect(metaFor(parseRoute("/icons/bell")).description).toContain("notification");
  });

  test("search finds icons by other words", async () => {
    const root = document.createElement("div");
    document.body.appendChild(root);
    const app = createRoot(root);
    await act(async () => app.render(<App path="/" />));
    const input = root.querySelector<HTMLInputElement>("#icon-search");
    if (!input) throw new Error("no search box");
    await act(async () => {
      const set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value")?.set;
      set?.call(input, "notification");
      input.dispatchEvent(new Event("input", { bubbles: true }));
    });
    const names = Array.from(root.querySelectorAll("#icons .tile span"), (el) => el.textContent);
    expect(names.length).toBeLessThan(20);
    expect(names).toContain("bell");
    act(() => app.unmount());
    root.remove();
  });
});

describe("copy SVG and saved settings", () => {
  test("static SVG follows the chosen look and drops the motion markup", async () => {
    const { iconSvg: build } = await import("../site/src/svg");
    // iconSvg renders through React, so keep it inside act() in tests.
    const iconSvg = (...a: Parameters<typeof build>) => {
      let out = "";
      act(() => {
        out = build(...a);
      });
      return out;
    };
    const outline = iconSvg("bell", { variant: "outline", size: 24, strokeWidth: 1, color: null });
    expect(outline).toContain('stroke-width="1"');
    expect(outline).toContain('stroke="currentColor"');
    expect(outline).not.toMatch(/class=|data-im|pathLength|style=/);
    const filled = iconSvg("wallet", { variant: "filled", size: 32, strokeWidth: 1.5, color: "#e11d48" });
    expect(filled).toContain('width="32"');
    expect(filled).toContain('fill="#e11d48"');
    expect(filled).toContain('mask="url(#wallet-cutout)"');
    const duo = iconSvg("bell", { variant: "duotone", size: 24, strokeWidth: 1.75, color: null });
    expect(duo).toContain('fill-opacity="0.2"');
  });

  test("saved settings are validated", async () => {
    const { parseSettings } = await import("../site/src/settings");
    const { DEFAULT_SETTINGS } = await import("../site/src/data");
    expect(parseSettings(null)).toEqual(DEFAULT_SETTINGS);
    expect(parseSettings("not json")).toEqual(DEFAULT_SETTINGS);
    const s = parseSettings(JSON.stringify({ strokeWidth: 1, variant: "duotone", color: "#00a862", size: 9999, trigger: ["loop", "bogus"] }));
    expect(s).toMatchObject({ strokeWidth: 1, variant: "duotone", color: "#00a862", size: DEFAULT_SETTINGS.size, trigger: ["loop"] });
    expect(parseSettings(JSON.stringify({ color: "red;}" })).color).toBeNull();
  });

  test("saved settings apply after hydration without a mismatch", async () => {
    localStorage.setItem("iconimotion:settings", JSON.stringify({ strokeWidth: 1 }));
    const root = document.createElement("div");
    root.innerHTML = renderToString(<App path="/icons/bell" />);
    document.body.appendChild(root);
    const errors: unknown[] = [];
    const spy = vi.spyOn(console, "error").mockImplementation((...a) => errors.push(a));
    let app: ReturnType<typeof hydrateRoot> | undefined;
    await act(async () => {
      app = hydrateRoot(root, <App path="/icons/bell" />, { onRecoverableError: (e) => errors.push(e) });
    });
    spy.mockRestore();
    expect(errors.map(String)).toEqual([]);
    expect(root.querySelector(".stage svg")?.getAttribute("stroke-width")).toBe("1");
    expect(root.textContent).toContain("stroke 1");
    // The svg tab fills in with the saved stroke width.
    const svgTab = Array.from(root.querySelectorAll<HTMLButtonElement>('[role="tab"]')).find((b) => b.textContent === "svg");
    await act(async () => {
      svgTab?.click();
      await new Promise((r) => setTimeout(r, 20));
    });
    expect(root.querySelector(".code code")?.textContent).toContain('stroke-width="1"');
    act(() => app?.unmount());
    root.remove();
    localStorage.removeItem("iconimotion:settings");
  });
});
