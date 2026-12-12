import { createIcon } from "../core/createIcon";

export const WhiteNoiseIcon = /* @__PURE__ */ createIcon({
  name: "white-noise",
  category: "baby",
  accent: "pulse",
  nodes: [
    { d: "M12 7a6 6 0 1 1 0 12a6 6 0 1 1 0 -12", shape: "solid" },
    { d: "M8.5 13c.9-1.6 1.85-1.6 2.6 0s1.7 1.6 2.6 0 1.75-1.6 2.3 0", shape: "cut" },
    { d: "M19.37 7.84A9 9 0 0 1 19.37 18.16", accent: true },
    { d: "M4.63 18.16A9 9 0 0 1 4.63 7.84", accent: true },
    { d: "M9 20.75L15 20.75" },
  ],
});
