import { createIcon } from "../core/createIcon";

export const CarSeatIcon = /* @__PURE__ */ createIcon({
  name: "car-seat",
  category: "baby",
  accent: "redraw",
  nodes: [
    { d: "M4.5 3.5h3.5l1.75 9h8.25a2.5 2.5 0 0 1 0 5H9.5a3 3 0 0 1-2.9-2.3Z", shape: "solid" },
    { d: "M8 17.5L6.95 19.61Q6.5 20.5 7.5 20.5L18.5 20.5Q19.5 20.5 19.05 19.61L18 17.5" },
    { d: "M7.25 7.75L13 12.5", accent: true, shape: "cut" },
  ],
});
