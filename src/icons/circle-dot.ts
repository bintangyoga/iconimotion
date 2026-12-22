import { createIcon } from "../core/createIcon";

export const CircleDotIcon = /* @__PURE__ */ createIcon({
  name: "circle-dot",
  category: "status",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 9.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "cut" },
  ],
});
