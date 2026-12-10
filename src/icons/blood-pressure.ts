import { createIcon } from "../core/createIcon";

export const BloodPressureIcon = /* @__PURE__ */ createIcon({
  name: "blood-pressure",
  category: "health",
  accent: "needle",
  nodes: [
    { d: "M5.5 11.5H10.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V14a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M5.75 16L10.25 16", shape: "cut" },
    { d: "M13 16h2a1.5 1.5 0 0 0 1.5-1.5V12.5" },
    { d: "M16.5 3.25a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", shape: "solid" },
    { d: "M16.5 7.75L18.25 6", accent: true, shape: "cut" },
  ],
});
