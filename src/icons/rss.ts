import { createIcon } from "../core/createIcon";

export const RssIcon = /* @__PURE__ */ createIcon({
  name: "rss",
  category: "communication",
  accent: "pulse",
  nodes: [
    { d: "M5.5 17.25a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", filled: true, shape: "solid" },
    { d: "M4.5 12.5A7 7 0 0 1 11.5 19.5", accent: true },
    { d: "M4.5 4.5A15 15 0 0 1 19.5 19.5", accent: true },
  ],
});
