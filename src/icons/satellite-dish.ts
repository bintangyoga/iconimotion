import { createIcon } from "../core/createIcon";

export const SatelliteDishIcon = /* @__PURE__ */ createIcon({
  name: "satellite-dish",
  category: "communication",
  accent: "pulse",
  nodes: [
    { d: "M3.5 10a7.5 7.5 0 0 0 10.5 10.5Z", shape: "solid" },
    { d: "M8.75 15.25L12 12" },
    { d: "M12 8A4 4 0 0 1 16 12", accent: true },
    { d: "M12 4A8 8 0 0 1 20 12", accent: true },
  ],
});
