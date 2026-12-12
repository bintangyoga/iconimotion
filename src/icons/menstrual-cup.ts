import { createIcon } from "../core/createIcon";

export const MenstrualCupIcon = /* @__PURE__ */ createIcon({
  name: "menstrual-cup",
  category: "women",
  accent: "swing",
  nodes: [
    { d: "M6.5 4.5h11c0 5.5-2.2 9.25-5.5 9.25S6.5 10 6.5 4.5Z", shape: "solid" },
    { d: "M8 7L16 7", shape: "cut" },
    { d: "M12 13.75L12 20.5", accent: true },
    { d: "M10.75 16.75L13.25 16.75", accent: true },
    { d: "M10.75 19L13.25 19", accent: true },
  ],
});
