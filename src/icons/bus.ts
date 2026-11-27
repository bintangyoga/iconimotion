import { createIcon } from "../core/createIcon";

export const BusIcon = /* @__PURE__ */ createIcon({
  name: "bus",
  category: "travel",
  accent: "lift",
  nodes: [
    { d: "M7.5 3.5H16.5a3 3 0 0 1 3 3V15a3 3 0 0 1 -3 3H7.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M4.5 10.5L19.5 10.5", shape: "cut" },
    { d: "M8 14.25h.01", shape: "cut" },
    { d: "M16 14.25h.01", shape: "cut" },
    { d: "M7.5 18L7.5 20.5" },
    { d: "M16.5 18L16.5 20.5" },
  ],
});
