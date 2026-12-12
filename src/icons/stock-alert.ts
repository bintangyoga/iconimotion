import { createIcon } from "../core/createIcon";

export const StockAlertIcon = /* @__PURE__ */ createIcon({
  name: "stock-alert",
  category: "commerce",
  accent: "pulse",
  nodes: [
    { d: "M4.5 3H11.5a2 2 0 0 1 2 2V12a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M2.5 6.25L13.5 6.25", shape: "cut" },
    { d: "M8 3L8 6.25", shape: "cut" },
    { d: "M19.25 16L20.96 19.43Q21.5 20.5 20.3 20.5L13.7 20.5Q12.5 20.5 13.04 19.43L16.46 12.57Q17 11.5 17.54 12.57Z", accent: true, shape: "solid" },
    { d: "M17 15L17 16.75", accent: true, shape: "cut" },
    { d: "M17 18.75h.01", accent: true, shape: "cut" },
  ],
});
