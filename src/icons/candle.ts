import { createIcon } from "../core/createIcon";

export const CandleIcon = /* @__PURE__ */ createIcon({
  name: "candle",
  category: "household",
  accent: "wiggle",
  nodes: [
    { d: "M10 10.5H14a1.5 1.5 0 0 1 1.5 1.5V19a1.5 1.5 0 0 1 -1.5 1.5H10a1.5 1.5 0 0 1 -1.5 -1.5V12a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M12 8.5L12 10.5" },
    { d: "M10.75 13.5L10.75 15.5", shape: "cut" },
    { d: "M12 7c-1.3 0-2.1-.8-2.1-1.9 0-1.2 1.1-1.9 2.1-3.3 1 1.4 2.1 2.1 2.1 3.3C14.1 6.2 13.3 7 12 7Z", accent: true, shape: "solid" },
  ],
});
