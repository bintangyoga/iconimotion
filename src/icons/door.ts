import { createIcon } from "../core/createIcon";

export const DoorIcon = /* @__PURE__ */ createIcon({
  name: "door",
  category: "household",
  accent: "open",
  pivot: [5.5, 12],
  nodes: [
    { d: "M5.5 20.5V5A1.5 1.5 0 0 1 7 3.5h10A1.5 1.5 0 0 1 18.5 5v15.5", accent: true, shape: "solid" },
    { d: "M3 20.5L21 20.5" },
    { d: "M9.5 6.5H14.5a1 1 0 0 1 1 1V10a1 1 0 0 1 -1 1H9.5a1 1 0 0 1 -1 -1V7.5a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M15.25 13.5h.01", accent: true, shape: "cut" },
  ],
});
