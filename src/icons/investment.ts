import { createIcon } from "../core/createIcon";

export const InvestmentIcon = /* @__PURE__ */ createIcon({
  name: "investment",
  category: "finance",
  accent: "wiggle",
  nodes: [
    { d: "M12 11.25a4.75 4.75 0 1 1 0 9.5a4.75 4.75 0 1 1 0 -9.5", shape: "solid" },
    { d: "M12 14a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M12 11.25L12 8" },
    { d: "M12 8c0-2.5-2-4.5-5.5-4.5 0 2.5 2 4.5 5.5 4.5Z", accent: true, shape: "solid" },
    { d: "M12 8c0-2.5 2-4.5 5.5-4.5 0 2.5-2 4.5-5.5 4.5Z", accent: true, shape: "solid" },
  ],
});
