import { createIcon } from "../core/createIcon";

export const TwoFactorIcon = /* @__PURE__ */ createIcon({
  name: "two-factor",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M6.5 2.5H11a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H6.5a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7.5 16.5L10 16.5", shape: "cut" },
    { d: "M17.5 12.5a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M15.75 16.6L16.58 17.43Q17 17.85 17.4 17.4L19.25 15.35", accent: true, shape: "cut" },
  ],
});
