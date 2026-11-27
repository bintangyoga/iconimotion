import { createIcon } from "../core/createIcon";

export const HourglassIcon = /* @__PURE__ */ createIcon({
  name: "hourglass",
  category: "status",
  accent: "flip",
  nodes: [
    { d: "M5.5 3.5L18.5 3.5" },
    { d: "M5.5 20.5L18.5 20.5" },
    { d: "M7.5 3.5v2.2a4.5 4.5 0 0 0 1.9 3.7L12 12l2.6-2.6a4.5 4.5 0 0 0 1.9-3.7V3.5", shape: "solid" },
    { d: "M7.5 20.5L7.5 18.3A4.5 4.5 0 0 1 9.4 14.6L12 12L14.6 14.6A4.5 4.5 0 0 1 16.5 18.3L16.5 20.5", shape: "solid" },
  ],
});
