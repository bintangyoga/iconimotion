import { createIcon } from "../core/createIcon";

export const BurgerIcon = /* @__PURE__ */ createIcon({
  name: "burger",
  category: "food",
  accent: "lift",
  nodes: [
    { d: "M4.5 10.5a7.5 6 0 0 1 15 0Z", accent: true, shape: "solid" },
    { d: "M9.5 8h.01", accent: true, shape: "cut" },
    { d: "M12 6.8h.01", accent: true, shape: "cut" },
    { d: "M14.5 8h.01", accent: true, shape: "cut" },
    { d: "M5.5 12.25H18.5a1.5 1.5 0 0 1 1.5 1.5V13.75a1.5 1.5 0 0 1 -1.5 1.5H5.5a1.5 1.5 0 0 1 -1.5 -1.5V13.75a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M4.5 17h15v1a2.5 2.5 0 0 1-2.5 2.5h-10A2.5 2.5 0 0 1 4.5 18Z", shape: "solid" },
  ],
});
