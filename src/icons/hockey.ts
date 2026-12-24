import { createIcon } from "../core/createIcon";

export const HockeyIcon = /* @__PURE__ */ createIcon({
  name: "hockey",
  category: "sports",
  accent: "nudge-right",
  nodes: [
    { d: "M17 3.5L10.89 15.71Q10 17.5 8 17.5L4 17.5" },
    { d: "M16.75 15.25a3.75 1.5 0 1 1 0 3a3.75 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
    { d: "M13 16.75v1.75c0 .83 1.68 1.5 3.75 1.5s3.75-.67 3.75-1.5v-1.75", accent: true, shape: "solid" },
  ],
});
