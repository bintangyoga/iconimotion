import { createIcon } from "../core/createIcon";

export const BannerCarouselIcon = /* @__PURE__ */ createIcon({
  name: "banner-carousel",
  category: "marketplace",
  accent: "nudge-left",
  nodes: [
    { d: "M5.5 3.5H18.5a3 3 0 0 1 3 3V12.5a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7.25 7.5L6.38 8.5Q5.5 9.5 6.38 10.5L7.25 11.5", accent: true, shape: "cut" },
    { d: "M16.75 7.5L17.62 8.5Q18.5 9.5 17.62 10.5L16.75 11.5", accent: true, shape: "cut" },
    { d: "M8 19.5h.01" },
    { d: "M11 19.5L13 19.5", accent: true },
    { d: "M16 19.5h.01" },
  ],
});
