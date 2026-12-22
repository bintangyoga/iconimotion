import { createIcon } from "../core/createIcon";

export const LocateIcon = /* @__PURE__ */ createIcon({
  name: "locate",
  category: "navigation",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M12 5.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M12 2.5L12 5.5" },
    { d: "M12 18.5L12 21.5" },
    { d: "M2.5 12L5.5 12" },
    { d: "M18.5 12L21.5 12" },
    { d: "M12 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
  ],
});
