import { createIcon } from "../core/createIcon";

export const GradientIcon = /* @__PURE__ */ createIcon({
  name: "gradient",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z" },
    { d: "M10.5 3.5H6.5A3 3 0 0 0 3.5 6.5v11a3 3 0 0 0 3 3h4Z", shape: "solid" },
    { d: "M14 7h.01", accent: true, shape: "solid" },
    { d: "M14 12h.01", accent: true, shape: "solid" },
    { d: "M14 17h.01", accent: true, shape: "solid" },
    { d: "M17.5 9.5h.01", accent: true, shape: "solid" },
    { d: "M17.5 14.5h.01", accent: true, shape: "solid" },
  ],
});
