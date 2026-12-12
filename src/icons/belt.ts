import { createIcon } from "../core/createIcon";

export const BeltIcon = /* @__PURE__ */ createIcon({
  name: "belt",
  category: "clothing",
  accent: "nudge-left",
  nodes: [
    { d: "M4.5 7H8a2 2 0 0 1 2 2V15a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V9a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5 12L10 12", accent: true, shape: "cut" },
    { d: "M10 9.5h9a2.5 2.5 0 0 1 0 5h-9Z", shape: "solid" },
    { d: "M13.5 12h.01", shape: "cut" },
    { d: "M16 12h.01", shape: "cut" },
    { d: "M18.5 12h.01", shape: "cut" },
  ],
});
