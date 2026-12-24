import { createIcon } from "../core/createIcon";

export const RecentlyViewedIcon = /* @__PURE__ */ createIcon({
  name: "recently-viewed",
  category: "marketplace",
  accent: "spin",
  pivot: [12, 12],
  nodes: [
    { d: "M3.5 12A8.5 8.5 0 1 0 6 6", accent: true },
    { d: "M6 2.5L6 4.5Q6 6 7.5 6L9.5 6", accent: true },
    { d: "M12.25 10.5L14.5 10.5Q15.5 10.5 15.42 11.5L15.08 15.76Q15 16.75 14 16.75L10.5 16.75Q9.5 16.75 9.42 15.76L9.08 11.5Q9 10.5 10 10.5Z", shape: "solid" },
    { d: "M10.75 12L10.75 10A1.5 1.5 0 0 1 13.75 10L13.75 12" },
  ],
});
