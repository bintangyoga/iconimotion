import { createIcon } from "../core/createIcon";

export const CeilingLightIcon = /* @__PURE__ */ createIcon({
  name: "ceiling-light",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M12 3L12 7" },
    { d: "M5 14a7 7 0 0 1 14 0Z", shape: "solid" },
    { d: "M12 17L12 20.5", accent: true },
    { d: "M7.5 16.5L6 19.5", accent: true },
    { d: "M16.5 16.5L18 19.5", accent: true },
  ],
});
