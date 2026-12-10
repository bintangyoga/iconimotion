import { createIcon } from "../core/createIcon";

export const CarSeatIcon = /* @__PURE__ */ createIcon({
  name: "car-seat",
  category: "baby",
  accent: "pulse",
  nodes: [
    { d: "M7.5 15.5V7.5a4.5 4.5 0 0 1 9 0v8Z", shape: "solid" },
    { d: "M7 15.5H17a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H7a2.5 2.5 0 0 1 -2.5 -2.5V18a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M10 8.75L12 13", shape: "cut" },
    { d: "M14 8.75L12 13", shape: "cut" },
    { d: "M11 18L13 18", accent: true, shape: "cut" },
  ],
});
