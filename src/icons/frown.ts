import { createIcon } from "../core/createIcon";

export const FrownIcon = /* @__PURE__ */ createIcon({
  name: "frown",
  category: "general",
  accent: "nudge-down",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8.5 16.5a4.5 4.5 0 0 1 7 0", shape: "cut" },
    { d: "M9 9.5h.01", shape: "cut" },
    { d: "M15 9.5h.01", shape: "cut" },
  ],
});
