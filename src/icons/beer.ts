import { createIcon } from "../core/createIcon";

export const BeerIcon = /* @__PURE__ */ createIcon({
  name: "beer",
  category: "food",
  accent: "tilt",
  nodes: [
    { d: "M5.5 9L5.5 18.5Q5.5 20.5 7.5 20.5L13.5 20.5Q15.5 20.5 15.5 18.5L15.5 9", shape: "solid" },
    { d: "M15.5 11.5h1.5a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-1.5" },
    { d: "M5 7.5A2 2 0 0 1 8 5.77A2.5 2.5 0 1 1 13 5.77A2 2 0 0 1 16 7.5Z", accent: true, shape: "solid" },
    { d: "M9 12L9 17.5", shape: "cut" },
    { d: "M12 12L12 17.5", shape: "cut" },
  ],
});
