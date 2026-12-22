import { createIcon } from "../core/createIcon";

export const PayLaterIcon = /* @__PURE__ */ createIcon({
  name: "pay-later",
  category: "marketplace",
  accent: "hand",
  pivot: [17.25, 17.25],
  nodes: [
    { d: "M10.5 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v4" },
    { d: "M2.5 8.25L16.5 8.25" },
    { d: "M17.25 13.5a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M17.25 15.5L17.25 16.75Q17.25 17.25 17.68 17.51L18.5 18", accent: true, shape: "cut" },
  ],
});
