import { createIcon } from "../core/createIcon";

export const PortfolioIcon = /* @__PURE__ */ createIcon({
  name: "portfolio",
  category: "finance",
  accent: "redraw",
  nodes: [
    { d: "M6 7.5H18a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V10.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9 7.5L9 5.7Q9 4.5 10.2 4.5L13.8 4.5Q15 4.5 15 5.7L15 7.5" },
    { d: "M7 16.5L9.29 14.21Q10 13.5 10.86 14.01L11.64 14.49Q12.5 15 13.25 14.34L17 11", accent: true, shape: "cut" },
  ],
});
