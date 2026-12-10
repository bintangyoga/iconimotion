import { createIcon } from "../core/createIcon";

export const ButterflyIcon = /* @__PURE__ */ createIcon({
  name: "butterfly",
  category: "nature",
  accent: "flip-x",
  nodes: [
    { d: "M12 7.5L12 18" },
    { d: "M12 7.5c-.4-1.6-1.3-2.8-2.8-3.6" },
    { d: "M12 7.5c.4-1.6 1.3-2.8 2.8-3.6" },
    { d: "M9.32 6.79A4 3 35 1 1 5.88 11.71A4 3 35 1 1 9.32 6.79", accent: true, shape: "solid" },
    { d: "M14.68 6.79A4 3 -35 1 1 18.12 11.71A4 3 -35 1 1 14.68 6.79", accent: true, shape: "solid" },
    { d: "M7.1 13.17A3 2.4 -30 1 1 9.5 17.33A3 2.4 -30 1 1 7.1 13.17", accent: true, shape: "solid" },
    { d: "M16.9 13.17A3 2.4 30 1 1 14.5 17.33A3 2.4 30 1 1 16.9 13.17", accent: true, shape: "solid" },
  ],
});
