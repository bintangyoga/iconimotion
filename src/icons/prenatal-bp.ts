import { createIcon } from "../core/createIcon";

export const PrenatalBpIcon = /* @__PURE__ */ createIcon({
  name: "prenatal-bp",
  category: "pregnancy",
  accent: "needle",
  nodes: [
    { d: "M5.59 5.43A1.91 1.91 0 1 1 5.59 9.25A1.91 1.91 0 1 1 5.59 5.43", shape: "solid" },
    { d: "M3.68 20.73L3.68 12.44A1.91 1.91 0 0 1 7.5 12.44L7.5 12.69A3.4 3.4 0 1 1 6.65 19.2L6.65 20.73Z", shape: "solid" },
    { d: "M17 2.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", shape: "solid" },
    { d: "M17 7L18.75 5.25", accent: true, shape: "cut" },
    { d: "M17 11.5v2.5a2 2 0 0 1-2 2h-1" },
  ],
});
