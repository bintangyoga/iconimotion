import { createIcon } from "../core/createIcon";

export const CircleArrowRightIcon = /* @__PURE__ */ createIcon({
  name: "circle-arrow-right",
  category: "navigation",
  accent: "nudge-right",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M7.5 12L16.5 12", accent: true, shape: "cut" },
    { d: "M12.5 8L15.44 10.94Q16.5 12 15.44 13.06L12.5 16", accent: true, shape: "cut" },
  ],
});
