import { createIcon } from "../core/createIcon";

export const WarehouseIcon = /* @__PURE__ */ createIcon({
  name: "warehouse",
  category: "commerce",
  accent: "redraw",
  nodes: [
    { d: "M4.5 20L4.5 9.7Q4.5 8.5 5.53 7.88L10.97 4.62Q12 4 13.03 4.62L18.47 7.88Q19.5 8.5 19.5 9.7L19.5 20", shape: "solid" },
    { d: "M8 20L8 13.5Q8 12.5 9 12.5L15 12.5Q16 12.5 16 13.5L16 20", shape: "cut" },
    { d: "M8 15L16 15", accent: true, shape: "cut" },
    { d: "M8 17.5L16 17.5", accent: true, shape: "cut" },
  ],
});
