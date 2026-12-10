import { createIcon } from "../core/createIcon";

export const CircleArrowLeftIcon = /* @__PURE__ */ createIcon({
  name: "circle-arrow-left",
  category: "navigation",
  accent: "nudge-left",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M16.5 12L7.5 12", accent: true, shape: "cut" },
    { d: "M11.5 8L8.56 10.94Q7.5 12 8.56 13.06L11.5 16", accent: true, shape: "cut" },
  ],
});
