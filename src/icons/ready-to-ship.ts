import { createIcon } from "../core/createIcon";

export const ReadyToShipIcon = /* @__PURE__ */ createIcon({
  name: "ready-to-ship",
  category: "marketplace",
  accent: "sway",
  pivot: [18.5, 6],
  amplitude: 3,
  nodes: [
    { d: "M5 10H13.5a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V12a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3 13.25L15.5 13.25", shape: "cut" },
    { d: "M9.25 10L9.25 13.25", shape: "cut" },
    { d: "M18.5 20.5L18.5 4" },
    { d: "M20 4.88L20.98 5.45Q21.5 5.75 20.98 6.05L19.02 7.2Q18.5 7.5 18.5 6.9L18.5 4.6Q18.5 4 19.02 4.3Z", accent: true, shape: "solid" },
  ],
});
