import { createIcon } from "../core/createIcon";

export const StockOutIcon = /* @__PURE__ */ createIcon({
  name: "stock-out",
  category: "commerce",
  accent: "nudge-up",
  nodes: [
    { d: "M3 14L3 19Q3 20.5 4.5 20.5L19.5 20.5Q21 20.5 21 19L21 14" },
    { d: "M9.5 10.5H14.5a2 2 0 0 1 2 2V16a2 2 0 0 1 -2 2H9.5a2 2 0 0 1 -2 -2V12.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.5 13L16.5 13", shape: "cut" },
    { d: "M12 10.5L12 13", shape: "cut" },
    { d: "M12 7.5L12 2.5", accent: true },
    { d: "M9.75 4.75L11.58 2.92Q12 2.5 12.42 2.92L14.25 4.75", accent: true },
  ],
});
