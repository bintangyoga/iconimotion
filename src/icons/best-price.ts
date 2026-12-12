import { createIcon } from "../core/createIcon";

export const BestPriceIcon = /* @__PURE__ */ createIcon({
  name: "best-price",
  category: "marketplace",
  accent: "swing",
  nodes: [
    { d: "M12 3a6 6 0 1 1 0 12a6 6 0 1 1 0 -12", shape: "solid" },
    { d: "M8.5 13.75L7.64 20.01Q7.5 21 8.37 20.51L11.13 18.99Q12 18.5 12.87 18.99L15.63 20.51Q16.5 21 16.36 20.01L15.5 13.75" },
    { d: "M14 7L10 11", accent: true, shape: "cut" },
    { d: "M10.25 7.25h.01", accent: true, shape: "cut" },
    { d: "M13.75 10.75h.01", accent: true, shape: "cut" },
  ],
});
