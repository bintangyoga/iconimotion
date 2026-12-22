import { createIcon } from "../core/createIcon";

export const HealthyPlateIcon = /* @__PURE__ */ createIcon({
  name: "healthy-plate",
  category: "pregnancy",
  accent: "wiggle",
  amplitude: 4,
  nodes: [
    { d: "M13 4.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M13 7.25a4.75 4.75 0 1 1 0 9.5a4.75 4.75 0 1 1 0 -9.5", shape: "cut" },
    { d: "M11.71 13.84A3 3 35 0 1 14.29 10.16A3 3 35 0 1 11.71 13.84Z", accent: true, shape: "cut" },
    { d: "M2.75 4v3.5a1 1 0 0 0 2 0V4" },
    { d: "M3.75 8.5L3.75 20" },
  ],
});
