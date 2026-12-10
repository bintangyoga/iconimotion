import { createIcon } from "../core/createIcon";

export const SalaryIcon = /* @__PURE__ */ createIcon({
  name: "salary",
  category: "finance",
  accent: "nudge-up",
  nodes: [
    { d: "M6.5 10L6.5 5Q6.5 3.5 8 3.5L16 3.5Q17.5 3.5 17.5 5L17.5 10", accent: true },
    { d: "M12 6.75h.01", accent: true },
    { d: "M6 10H18a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V12.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4.25 11L10.99 15.35Q12 16 13.01 15.35L19.75 11", shape: "cut" },
  ],
});
