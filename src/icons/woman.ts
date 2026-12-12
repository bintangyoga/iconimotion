import { createIcon } from "../core/createIcon";

export const WomanIcon = /* @__PURE__ */ createIcon({
  name: "woman",
  category: "women",
  accent: "lift",
  nodes: [
    { d: "M5.5 21a6.5 6.5 0 0 1 13 0" },
    { d: "M12 6.25a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", accent: true, shape: "solid" },
    { d: "M12 3.15a2.25 1.6 0 1 1 0 3.2a2.25 1.6 0 1 1 0 -3.2", accent: true, filled: true, shape: "solid" },
  ],
});
