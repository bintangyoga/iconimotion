import { createIcon } from "../core/createIcon";

export const TouchpadIcon = /* @__PURE__ */ createIcon({
  name: "touchpad",
  category: "devices",
  accent: "pulse",
  amplitude: 2.2,
  nodes: [
    { d: "M6.5 4H17.5a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 14.5L20.5 14.5", shape: "cut" },
    { d: "M12 14.5L12 20", accent: true, shape: "cut" },
  ],
});
