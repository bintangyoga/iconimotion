import { createIcon } from "../core/createIcon";

export const SecurityGuardIcon = /* @__PURE__ */ createIcon({
  name: "security-guard",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M5 20.5a7 7 0 0 1 14 0" },
    { d: "M9 9a3 3 0 0 0 6 0" },
    { d: "M7.5 9L16.5 9", accent: true },
    { d: "M9 9L9 7.25Q9 6.25 9.86 5.75L11.14 5Q12 4.5 12.86 5L14.14 5.75Q15 6.25 15 7.25L15 9", accent: true, shape: "solid" },
  ],
});
