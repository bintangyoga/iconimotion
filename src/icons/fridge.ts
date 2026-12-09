import { createIcon } from "../core/createIcon";

export const FridgeIcon = /* @__PURE__ */ createIcon({
  name: "fridge",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M8 2.5H16a2.5 2.5 0 0 1 2.5 2.5V19a2.5 2.5 0 0 1 -2.5 2.5H8a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M5.5 9.5L18.5 9.5", shape: "cut" },
    { d: "M8.5 5L8.5 7", accent: true, shape: "cut" },
    { d: "M8.5 12.5L8.5 16", accent: true, shape: "cut" },
  ],
});
