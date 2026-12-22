import { createIcon } from "../core/createIcon";

export const PearIcon = /* @__PURE__ */ createIcon({
  name: "pear",
  category: "food",
  accent: "sway",
  pivot: [12.8, 4.6],
  amplitude: 3,
  nodes: [
    { d: "M12 7c-1.8 0-2.6 1.5-3 3.1-.4 1.6-3 3.2-3 6.1a6 4.3 0 0 0 12 0c0-2.9-2.6-4.5-3-6.1-.4-1.6-1.2-3.1-3-3.1Z", shape: "solid" },
    { d: "M12 7c0-1.5.3-2.6 1-3.5" },
    { d: "M12.8 4.6c.9-1.3 2.4-1.9 4-1.5-.8 1.4-2.3 2-4 1.5Z", accent: true, shape: "solid" },
  ],
});
