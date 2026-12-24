import { createIcon } from "../core/createIcon";

export const WashingMachineIcon = /* @__PURE__ */ createIcon({
  name: "washing-machine",
  category: "household",
  accent: "wiggle",
  amplitude: 2.6,
  nodes: [
    { d: "M6.5 2.5H17.5a2.5 2.5 0 0 1 2.5 2.5V19a2.5 2.5 0 0 1 -2.5 2.5H6.5a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4 7L20 7", shape: "cut" },
    { d: "M7.5 4.75h.01", shape: "cut" },
    { d: "M10 4.75h.01", shape: "cut" },
    { d: "M12 9.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", shape: "cut" },
    { d: "M9.5 14.5c.8-.7 1.7-.7 2.5 0s1.7.7 2.5 0", accent: true, shape: "cut" },
  ],
});
