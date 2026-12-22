import { createIcon } from "../core/createIcon";

export const GenderEqualityIcon = /* @__PURE__ */ createIcon({
  name: "gender-equality",
  category: "women",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M12 3.5a5.25 5.25 0 1 1 0 10.5a5.25 5.25 0 1 1 0 -10.5", shape: "solid" },
    { d: "M12 14L12 21" },
    { d: "M9 18L15 18" },
    { d: "M9.75 7.5L14.25 7.5", accent: true, shape: "cut" },
    { d: "M9.75 10L14.25 10", accent: true, shape: "cut" },
  ],
});
