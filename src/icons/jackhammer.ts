import { createIcon } from "../core/createIcon";

export const JackhammerIcon = /* @__PURE__ */ createIcon({
  name: "jackhammer",
  category: "construction",
  accent: "wiggle",
  nodes: [
    { d: "M4.5 7L4.5 5.75Q4.5 4.5 5.75 4.5L18.25 4.5Q19.5 4.5 19.5 5.75L19.5 7", accent: true },
    { d: "M11.5 4.5H12.5a2.5 2.5 0 0 1 2.5 2.5V13a2.5 2.5 0 0 1 -2.5 2.5H11.5a2.5 2.5 0 0 1 -2.5 -2.5V7a2.5 2.5 0 0 1 2.5 -2.5Z", accent: true, shape: "solid" },
    { d: "M11 9.5L13 9.5", accent: true, shape: "cut" },
    { d: "M11 15.5L11 17.4Q11 18 11.3 18.52L11.7 19.23Q12 19.75 12.3 19.23L12.7 18.52Q13 18 13 17.4L13 15.5", accent: true, shape: "solid" },
    { d: "M3.5 20.5L8.5 20.5" },
    { d: "M15.5 20.5L20.5 20.5" },
  ],
});
