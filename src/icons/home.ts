import { createIcon } from "../core/createIcon";

export const HomeIcon = /* @__PURE__ */ createIcon({
  name: "home",
  category: "navigation",
  accent: "lift",
  nodes: [
    { d: "M5.5 10L5.5 17.5Q5.5 19.5 7.5 19.5L16.5 19.5Q18.5 19.5 18.5 17.5L18.5 10", shape: "solid" },
    { d: "M10 19.5L10 16Q10 15 11 15L13 15Q14 15 14 16L14 19.5", shape: "cut" },
    { d: "M3.5 11.5L10.84 5.45Q12 4.5 13.16 5.45L20.5 11.5", accent: true },
  ],
});
