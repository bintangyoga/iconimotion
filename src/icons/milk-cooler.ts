import { createIcon } from "../core/createIcon";

export const MilkCoolerIcon = /* @__PURE__ */ createIcon({
  name: "milk-cooler",
  category: "baby",
  accent: "flake",
  pivot: [12, 15],
  nodes: [
    { d: "M10.25 7V5.25a1.75 1.75 0 0 1 3.5 0V7" },
    { d: "M6.5 9.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V12.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9.5 7H14.5a1 1 0 0 1 1 1V8.5a1 1 0 0 1 -1 1H9.5a1 1 0 0 1 -1 -1V8a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M12 15L12 18", accent: true, shape: "cut" },
    { d: "M12 15L9.4 13.5", accent: true, shape: "cut" },
    { d: "M12 15L14.6 13.5", accent: true, shape: "cut" },
    { d: "M12 15L12 12", accent: true, shape: "cut" },
    { d: "M12 15L14.6 16.5", accent: true, shape: "cut" },
    { d: "M12 15L9.4 16.5", accent: true, shape: "cut" },
  ],
});
