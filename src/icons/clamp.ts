import { createIcon } from "../core/createIcon";

export const ClampIcon = /* @__PURE__ */ createIcon({
  name: "clamp",
  category: "construction",
  accent: "nudge-up",
  nodes: [
    { d: "M17 4.5H8A2.5 2.5 0 0 0 5.5 7v6A2.5 2.5 0 0 0 8 15.5h9" },
    { d: "M13 8H16a1 1 0 0 1 1 1V9a1 1 0 0 1 -1 1H13a1 1 0 0 1 -1 -1V9a1 1 0 0 1 1 -1Z", accent: true, shape: "solid" },
    { d: "M14.5 10L14.5 20.5", accent: true },
    { d: "M11.5 20.5L17.5 20.5", accent: true },
  ],
});
