import { createIcon } from "../core/createIcon";

export const SwimmingIcon = /* @__PURE__ */ createIcon({
  name: "swimming",
  category: "sports",
  accent: "nudge-right",
  nodes: [
    { d: "M17 5.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M4.5 12.5L8.25 9.16Q9 8.5 9.66 9.25L11.84 11.75Q12.5 12.5 13.5 12.5L16 12.5" },
    { d: "M2.5 17c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0", accent: true },
    { d: "M2.5 20.5C4 21.5 5.5 21.5 7 20.5C8.5 19.5 10 19.5 11.5 20.5C13 21.5 14.5 21.5 16 20.5C17.5 19.5 19 19.5 20.5 20.5", accent: true },
  ],
});
