import { createIcon } from "../core/createIcon";

export const MocktailIcon = /* @__PURE__ */ createIcon({
  name: "mocktail",
  category: "pregnancy",
  accent: "tilt",
  nodes: [
    { d: "M11.25 8L15.5 8Q17 8 16.85 9.49L15.9 19.01Q15.75 20.5 14.25 20.5L8.25 20.5Q6.75 20.5 6.6 19.01L5.65 9.49Q5.5 8 7 8Z", shape: "solid" },
    { d: "M10.5 11.75a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "cut" },
    { d: "M10.5 11.75L10.5 16.75", shape: "cut" },
    { d: "M14.25 8L17.5 3", accent: true },
    { d: "M17.5 3L20 3", accent: true },
  ],
});
