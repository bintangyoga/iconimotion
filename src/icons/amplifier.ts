import { createIcon } from "../core/createIcon";

export const AmplifierIcon = /* @__PURE__ */ createIcon({
  name: "amplifier",
  category: "music",
  accent: "pulse",
  nodes: [
    { d: "M5.5 3.5H18.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V6a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M3 8.5L21 8.5", shape: "cut" },
    { d: "M7 6h.01", shape: "cut" },
    { d: "M10 6h.01", shape: "cut" },
    { d: "M13 6h.01", shape: "cut" },
    { d: "M12 11.25a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", accent: true, shape: "cut" },
  ],
});
