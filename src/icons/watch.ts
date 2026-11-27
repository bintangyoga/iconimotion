import { createIcon } from "../core/createIcon";

export const WatchIcon = /* @__PURE__ */ createIcon({
  name: "watch",
  category: "devices",
  accent: "spin",
  nodes: [
    { d: "M9 6.5H15a3 3 0 0 1 3 3V14.5a3 3 0 0 1 -3 3H9a3 3 0 0 1 -3 -3V9.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8.5 6.5L8.86 3.99Q9 3 10 3L14 3Q15 3 15.14 3.99L15.5 6.5" },
    { d: "M8.5 17.5L8.86 20.01Q9 21 10 21L14 21Q15 21 15.14 20.01L15.5 17.5" },
    { d: "M12 9.5L12 11.2Q12 12 12.72 12.36L14 13", accent: true, shape: "cut" },
  ],
});
