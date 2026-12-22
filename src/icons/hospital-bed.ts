import { createIcon } from "../core/createIcon";

export const HospitalBedIcon = /* @__PURE__ */ createIcon({
  name: "hospital-bed",
  category: "health",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M3.5 5.5L3.5 19.5" },
    { d: "M20.5 11L20.5 19.5" },
    { d: "M5 12.5H19a1.5 1.5 0 0 1 1.5 1.5V14.5a1.5 1.5 0 0 1 -1.5 1.5H5a1.5 1.5 0 0 1 -1.5 -1.5V14a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M7.5 9H9a1.5 1.5 0 0 1 1.5 1.5V11a1.5 1.5 0 0 1 -1.5 1.5H7.5a1.5 1.5 0 0 1 -1.5 -1.5V10.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M15.5 3.5L15.5 8.5", accent: true },
    { d: "M13 6L18 6", accent: true },
  ],
});
