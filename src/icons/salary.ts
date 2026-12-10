import { createIcon } from "../core/createIcon";

export const SalaryIcon = /* @__PURE__ */ createIcon({
  name: "salary",
  category: "finance",
  accent: "nudge-up",
  nodes: [
    { d: "M5.5 10L5.5 5Q5.5 3.5 7 3.5L17 3.5Q18.5 3.5 18.5 5L18.5 10", accent: true },
    { d: "M12 5.25a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
    { d: "M6 10H18a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V12.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4.25 11L10.99 15.35Q12 16 13.01 15.35L19.75 11", shape: "cut" },
  ],
});
