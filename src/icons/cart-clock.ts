import { createIcon } from "../core/createIcon";

export const CartClockIcon = /* @__PURE__ */ createIcon({
  name: "cart-clock",
  category: "commerce",
  accent: "hand",
  pivot: [17.25, 16.75],
  nodes: [
    { d: "M2.75 3.5L3.5 3.5Q4.25 3.5 4.42 4.23L6.03 11.28Q6.25 12.25 7.25 12.25L11.75 12.25Q12.75 12.25 13.09 11.31L14.41 7.69Q14.75 6.75 13.75 6.75L5 6.75" },
    { d: "M7.5 14.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "solid" },
    { d: "M12 14.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "solid" },
    { d: "M17.25 12.75a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M17.25 14.55L17.25 16.25Q17.25 16.75 17.65 17.05L18.85 17.95", accent: true, shape: "cut" },
  ],
});
