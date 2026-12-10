import { createIcon } from "../core/createIcon";

export const BloodPressureIcon = /* @__PURE__ */ createIcon({
  name: "blood-pressure",
  category: "health",
  accent: "needle",
  nodes: [
    { d: "M5 12.5H10a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V14.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5.5 15.5L9.5 15.5", shape: "cut" },
    { d: "M15.5 13.5V15a2.5 2.5 0 0 1-2.5 2.5h-1" },
    { d: "M15.5 3.5a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "inset" },
    { d: "M15.5 8.5L17.75 6.25", accent: true, shape: "cut" },
  ],
});
