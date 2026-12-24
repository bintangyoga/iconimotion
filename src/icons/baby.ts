import { createIcon } from "../core/createIcon";

export const BabyIcon = /* @__PURE__ */ createIcon({
  name: "baby",
  category: "baby",
  accent: "sway",
  pivot: [12, 5.5],
  amplitude: 3,
  nodes: [
    { d: "M12 5.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M9.5 12.5h.01", shape: "cut" },
    { d: "M14.5 12.5h.01", shape: "cut" },
    { d: "M10 16a2.5 2.5 0 0 0 4 0", shape: "cut" },
    { d: "M12 5.5c0-2 2-3 3.5-2", accent: true },
  ],
});
