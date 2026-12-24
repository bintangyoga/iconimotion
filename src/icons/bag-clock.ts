import { createIcon } from "../core/createIcon";

export const BagClockIcon = /* @__PURE__ */ createIcon({
  name: "bag-clock",
  category: "commerce",
  accent: "hand",
  pivot: [12, 15],
  nodes: [
    { d: "M12 8L16.5 8Q18.5 8 18.34 9.99L17.66 18.51Q17.5 20.5 15.5 20.5L8.5 20.5Q6.5 20.5 6.34 18.51L5.66 9.99Q5.5 8 7.5 8Z", shape: "solid" },
    { d: "M9 10V7a3 3 0 0 1 6 0v3" },
    { d: "M12 12a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "cut" },
    { d: "M12 13.4L12 14.6Q12 15 12.32 15.24L13.2 15.9", accent: true, shape: "cut" },
  ],
});
