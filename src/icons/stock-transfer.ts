import { createIcon } from "../core/createIcon";

export const StockTransferIcon = /* @__PURE__ */ createIcon({
  name: "stock-transfer",
  category: "commerce",
  accent: "nudge-right",
  nodes: [
    { d: "M4.5 3H8a2 2 0 0 1 2 2V8a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M2.5 5.5L10 5.5", shape: "cut" },
    { d: "M6.25 3L6.25 5.5", shape: "cut" },
    { d: "M16 14H19.5a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H16a2 2 0 0 1 -2 -2V16a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M14 16.5L21.5 16.5", shape: "cut" },
    { d: "M17.75 14L17.75 16.5", shape: "cut" },
    { d: "M12.5 6.5L20 6.5", accent: true },
    { d: "M17.5 4L19.58 6.08Q20 6.5 19.58 6.92L17.5 9", accent: true },
    { d: "M11.5 17.5L4 17.5", accent: true },
    { d: "M6.5 15L4.42 17.08Q4 17.5 4.42 17.92L6.5 20", accent: true },
  ],
});
