import { createIcon } from "../core/createIcon";

export const IvDripIcon = /* @__PURE__ */ createIcon({
  name: "iv-drip",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M8 3.5h8a1.5 1.5 0 0 1 1.5 1.5v5a5.5 5 0 0 1-11 0V5A1.5 1.5 0 0 1 8 3.5Z", shape: "solid" },
    { d: "M9.5 7.5L14.5 7.5", shape: "cut" },
    { d: "M9.5 10.5L13 10.5", shape: "cut" },
    { d: "M12 15L12 17" },
    { d: "M12 20h.01", accent: true },
  ],
});
