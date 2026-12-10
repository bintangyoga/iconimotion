import { createIcon } from "../core/createIcon";

export const SatelliteDishIcon = /* @__PURE__ */ createIcon({
  name: "satellite-dish",
  category: "communication",
  accent: "pulse",
  nodes: [
    { d: "M4 10.5a9.5 9.5 0 0 0 9.5 9.5Z", shape: "solid" },
    { d: "M8.75 15.25L11.5 12.5" },
    { d: "M11.5 8A4.5 4.5 0 0 1 16 12.5", accent: true },
    { d: "M11.5 4.5A8 8 0 0 1 19.5 12.5", accent: true },
  ],
});
