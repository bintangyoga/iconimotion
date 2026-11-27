import { createIcon } from "../core/createIcon";

export const CandlestickIcon = /* @__PURE__ */ createIcon({
  name: "candlestick",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M6 4.5L6 7.5" },
    { d: "M5.5 7.5H6.5a1 1 0 0 1 1 1V13.5a1 1 0 0 1 -1 1H5.5a1 1 0 0 1 -1 -1V8.5a1 1 0 0 1 1 -1Z", accent: true, shape: "solid" },
    { d: "M6 14.5L6 18" },
    { d: "M12 3L12 5.5" },
    { d: "M11.5 5.5H12.5a1 1 0 0 1 1 1V14a1 1 0 0 1 -1 1H11.5a1 1 0 0 1 -1 -1V6.5a1 1 0 0 1 1 -1Z", accent: true, shape: "solid" },
    { d: "M12 15L12 19.5" },
    { d: "M18 7L18 10" },
    { d: "M17.5 10H18.5a1 1 0 0 1 1 1V15a1 1 0 0 1 -1 1H17.5a1 1 0 0 1 -1 -1V11a1 1 0 0 1 1 -1Z", accent: true, shape: "solid" },
    { d: "M18 16L18 20" },
  ],
});
