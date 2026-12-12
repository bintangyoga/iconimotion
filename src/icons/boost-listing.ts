import { createIcon } from "../core/createIcon";

export const BoostListingIcon = /* @__PURE__ */ createIcon({
  name: "boost-listing",
  category: "marketplace",
  accent: "nudge-up",
  nodes: [
    { d: "M5.5 2.5H12.5a2.5 2.5 0 0 1 2.5 2.5V14a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M6.5 5H11.5a1 1 0 0 1 1 1V9a1 1 0 0 1 -1 1H6.5a1 1 0 0 1 -1 -1V6a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M5.75 13.5L12.25 13.5", shape: "cut" },
    { d: "M15.5 15.25L17.19 13.56Q18.25 12.5 19.31 13.56L21 15.25", accent: true },
    { d: "M15.5 20L17.19 18.31Q18.25 17.25 19.31 18.31L21 20", accent: true },
  ],
});
