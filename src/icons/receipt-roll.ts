import { createIcon } from "../core/createIcon";

export const ReceiptRollIcon = /* @__PURE__ */ createIcon({
  name: "receipt-roll",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M7 3.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M7 6a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "cut" },
    { d: "M7 3.5H17.5a2 2 0 0 1 2 2V20.5l-1.5-1-1.5 1-1.5-1-1.5 1-1.5-1-1.5 1V7", accent: true },
    { d: "M13 9.5L16.5 9.5", accent: true },
    { d: "M13 12.75L16.5 12.75", accent: true },
    { d: "M13 16L15.5 16", accent: true },
  ],
});
