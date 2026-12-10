import { createIcon } from "../core/createIcon";

export const MehIcon = /* @__PURE__ */ createIcon({
  name: "meh",
  category: "general",
  accent: "tilt",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8.5 15.5L15.5 15.5", shape: "cut" },
    { d: "M9 9.5h.01", shape: "cut" },
    { d: "M15 9.5h.01", shape: "cut" },
  ],
});
