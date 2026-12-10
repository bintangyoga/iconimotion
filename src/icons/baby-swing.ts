import { createIcon } from "../core/createIcon";

export const BabySwingIcon = /* @__PURE__ */ createIcon({
  name: "baby-swing",
  category: "baby",
  accent: "swing",
  nodes: [
    { d: "M5.5 3.5L18.5 3.5" },
    { d: "M5.5 3.5L3 20.5" },
    { d: "M18.5 3.5L21 20.5" },
    { d: "M9.5 3.5L9.5 13", accent: true },
    { d: "M14.5 3.5L14.5 13", accent: true },
    { d: "M9.5 13H14.5a1.5 1.5 0 0 1 1.5 1.5V14.5a1.5 1.5 0 0 1 -1.5 1.5H9.5a1.5 1.5 0 0 1 -1.5 -1.5V14.5a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "solid" },
  ],
});
