import { act } from "react";
import { hydrateRoot } from "react-dom/client";
import { renderToString } from "react-dom/server";
import { App } from "../site/src/App";
import { headTags, metaFor, parseRoute } from "../site/src/seo";

describe("showcase site", () => {
  for (const path of ["/", "/icons/bell", "/icons/wallet", "/nope"]) {
    test(`prerendered ${path} hydrates without a mismatch`, async () => {
      const root = document.createElement("div");
      root.innerHTML = renderToString(<App path={path} />);
      document.body.appendChild(root);
      const errors: unknown[] = [];
      const spy = vi.spyOn(console, "error").mockImplementation((...a) => errors.push(a));
      await act(async () => {
        hydrateRoot(root, <App path={path} />, { onRecoverableError: (e) => errors.push(e) });
      });
      spy.mockRestore();
      root.remove();
      expect(errors.map(String)).toEqual([]);
    });
  }

  test("routes and head tags", () => {
    expect(parseRoute("/icons/bell.html")).toEqual({ kind: "icon", name: "bell" });
    expect(parseRoute("/icons/not-an-icon").kind).toBe("404");
    const head = headTags(metaFor(parseRoute("/icons/bell")));
    expect(head).toContain('<link rel="canonical" href="https://iconimotion.bintangyoga.dev/icons/bell" />');
    for (const m of head.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/g)) expect(() => JSON.parse(m[1] ?? "")).not.toThrow();
  });
});
