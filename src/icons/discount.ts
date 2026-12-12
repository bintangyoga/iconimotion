import { createIcon } from "../core/createIcon";

export const DiscountIcon = /* @__PURE__ */ createIcon({
  name: "discount",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M12.5 4.5L3.5 19.5" },
    { d: "M5.25 5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M10.75 15a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M18.5 4L18.5 19.5", accent: true },
    { d: "M15.5 16.5L17.93 18.93Q18.5 19.5 19.07 18.93L21.5 16.5", accent: true },
  ],
});
