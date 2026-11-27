import { createIcon } from "../core/createIcon";

export const BasketballIcon = /* @__PURE__ */ createIcon({
  name: "basketball",
  category: "sports",
  accent: "bounce",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M3 12L21 12", shape: "cut" },
    { d: "M12 3L12 21", shape: "cut" },
    { d: "M6 4.9c2.5 2 4 4.4 4 7.1s-1.5 5.1-4 7.1", shape: "cut" },
    { d: "M18 4.9c-2.5 2-4 4.4-4 7.1s1.5 5.1 4 7.1", shape: "cut" },
  ],
});
