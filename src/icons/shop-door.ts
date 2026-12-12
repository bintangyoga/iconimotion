import { createIcon } from "../core/createIcon";

export const ShopDoorIcon = /* @__PURE__ */ createIcon({
  name: "shop-door",
  category: "commerce",
  accent: "swing",
  nodes: [
    { d: "M5 21L5 5Q5 3 7 3L17 3Q19 3 19 5L19 21", shape: "solid" },
    { d: "M9 9.25L11.65 6.6Q12 6.25 12.35 6.6L15 9.25", accent: true, shape: "cut" },
    { d: "M8.75 9.25H15.25a1 1 0 0 1 1 1V12.75a1 1 0 0 1 -1 1H8.75a1 1 0 0 1 -1 -1V10.25a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M16 16.25L16 18.75", shape: "cut" },
  ],
});
