import { createIcon } from "../core/createIcon";

export const PackingStationIcon = /* @__PURE__ */ createIcon({
  name: "packing-station",
  category: "marketplace",
  accent: "lift",
  nodes: [
    { d: "M2.5 14.5L21.5 14.5" },
    { d: "M4.5 14.5L4.5 21" },
    { d: "M19.5 14.5L19.5 21" },
    { d: "M5 14.5V6.5A1.5 1.5 0 0 1 6.5 5h6A1.5 1.5 0 0 1 14 6.5v8Z", accent: true, shape: "solid" },
    { d: "M5 8.25L14 8.25", accent: true, shape: "cut" },
    { d: "M9.5 5L9.5 8.25", accent: true, shape: "cut" },
    { d: "M16 14.5V10.5A1 1 0 0 1 17 9.5h2a1 1 0 0 1 1 1v4Z", shape: "solid" },
  ],
});
