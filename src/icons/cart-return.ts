import { createIcon } from "../core/createIcon";

export const CartReturnIcon = /* @__PURE__ */ createIcon({
  name: "cart-return",
  category: "commerce",
  accent: "spin",
  pivot: [17.25, 15.75],
  nodes: [
    { d: "M2.75 3.5L3.5 3.5Q4.25 3.5 4.42 4.23L6.03 11.28Q6.25 12.25 7.25 12.25L11.75 12.25Q12.75 12.25 13.09 11.31L14.41 7.69Q14.75 6.75 13.75 6.75L5 6.75" },
    { d: "M7.5 14.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "solid" },
    { d: "M12 14.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "solid" },
    { d: "M21 15.75a3.75 3.75 0 1 1-1.4-2.92", accent: true },
    { d: "M19.9 10.5L19.9 12.6Q19.9 13.1 19.4 13.1L17.3 13.1", accent: true },
  ],
});
