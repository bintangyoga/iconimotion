import { createIcon } from "../core/createIcon";

export const FuelIcon = /* @__PURE__ */ createIcon({
  name: "fuel",
  category: "travel",
  accent: "wiggle",
  nodes: [
    { d: "M4.5 20.5V6a2 2 0 0 1 2-2h5a2 2 0 0 1 2 2v14.5", shape: "solid" },
    { d: "M3 20.5L15 20.5" },
    { d: "M8 7H10a1 1 0 0 1 1 1V9.5a1 1 0 0 1 -1 1H8a1 1 0 0 1 -1 -1V8a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M13.5 11h1.5a1.5 1.5 0 0 1 1.5 1.5v4a1.5 1.5 0 0 0 3 0V8.5L17 6", accent: true },
  ],
});
