import { act } from "react";
import { hydrateRoot } from "react-dom/client";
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
});
