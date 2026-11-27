import { createIcon } from "../core/createIcon";

export const PlugIcon = /* @__PURE__ */ createIcon({
  name: "plug",
  category: "devices",
  accent: "lift",
  nodes: [
    { d: "M9 3L9 7" },
    { d: "M15 3L15 7" },
    { d: "M6 7h12v3.5a6 6 0 0 1-12 0Z", shape: "solid" },
    { d: "M12 16.5L12 21" },
  ],
});
