import { createIcon } from "../core/createIcon";

export const ArrowUpDownIcon = /* @__PURE__ */ createIcon({
  name: "arrow-up-down",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M8 19.5L8 4.5", accent: true },
    { d: "M4.5 8L6.94 5.56Q8 4.5 9.06 5.56L11.5 8", accent: true },
    { d: "M16 4.5L16 19.5", accent: true },
    { d: "M12.5 16L14.94 18.44Q16 19.5 17.06 18.44L19.5 16", accent: true },
  ],
});
