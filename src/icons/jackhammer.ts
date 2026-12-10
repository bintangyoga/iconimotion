import { createIcon } from "../core/createIcon";

export const JackhammerIcon = /* @__PURE__ */ createIcon({
  name: "jackhammer",
  category: "construction",
  accent: "wiggle",
  nodes: [
    { d: "M5 4.5L19 4.5", accent: true },
    { d: "M12 4.5L12 7", accent: true },
    { d: "M12 7L14.5 7Q16 7 15.78 8.48L14.97 14.02Q14.75 15.5 13.25 15.5L10.75 15.5Q9.25 15.5 9.03 14.02L8.22 8.48Q8 7 9.5 7Z", accent: true, shape: "solid" },
    { d: "M9 11L15 11", accent: true, shape: "cut" },
    { d: "M12 15.5L12 19", accent: true },
    { d: "M4 21L9 21" },
    { d: "M15 21L20 21" },
  ],
});
