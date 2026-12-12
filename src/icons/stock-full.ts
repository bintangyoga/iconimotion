import { createIcon } from "../core/createIcon";

export const StockFullIcon = /* @__PURE__ */ createIcon({
  name: "stock-full",
  category: "commerce",
  accent: "redraw",
  nodes: [
    { d: "M7 2.5H17a2 2 0 0 1 2 2V10a2 2 0 0 1 -2 2H7a2 2 0 0 1 -2 -2V4.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5 5.75L19 5.75", shape: "cut" },
    { d: "M12 2.5L12 5.75", shape: "cut" },
    { d: "M5 14.5H17a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V16.5a2 2 0 0 1 2 -2Z" },
    { d: "M21 16.5L21 19" },
    { d: "M6.5 16.75L6.5 18.75", accent: true },
    { d: "M11 16.75L11 18.75", accent: true },
    { d: "M15.5 16.75L15.5 18.75", accent: true },
  ],
});
