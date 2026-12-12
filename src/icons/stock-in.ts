import { createIcon } from "../core/createIcon";

export const StockInIcon = /* @__PURE__ */ createIcon({
  name: "stock-in",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M3 14L3 19Q3 20.5 4.5 20.5L19.5 20.5Q21 20.5 21 19L21 14" },
    { d: "M9.5 10.5H14.5a2 2 0 0 1 2 2V16a2 2 0 0 1 -2 2H9.5a2 2 0 0 1 -2 -2V12.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.5 13L16.5 13", shape: "cut" },
    { d: "M12 10.5L12 13", shape: "cut" },
    { d: "M12 2.5L12 7.5", accent: true },
    { d: "M9.75 5.25L11.58 7.08Q12 7.5 12.42 7.08L14.25 5.25", accent: true },
  ],
});
