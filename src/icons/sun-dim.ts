import { createIcon } from "../core/createIcon";

export const SunDimIcon = /* @__PURE__ */ createIcon({
  name: "sun-dim",
  category: "weather",
  accent: "cog",
  nodes: [
    { d: "M12 8a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M12 4.5h.01" },
    { d: "M17.3 6.7h.01" },
    { d: "M19.5 12h.01" },
    { d: "M17.3 17.3h.01" },
    { d: "M12 19.5h.01" },
    { d: "M6.7 17.3h.01" },
    { d: "M4.5 12h.01" },
    { d: "M6.7 6.7h.01" },
  ],
});
