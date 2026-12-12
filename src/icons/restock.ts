import { createIcon } from "../core/createIcon";

export const RestockIcon = /* @__PURE__ */ createIcon({
  name: "restock",
  category: "commerce",
  accent: "spin",
  nodes: [
    { d: "M10 8.5H14a2 2 0 0 1 2 2V14a2 2 0 0 1 -2 2H10a2 2 0 0 1 -2 -2V10.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M8 11L16 11", shape: "cut" },
    { d: "M12 8.5L12 11", shape: "cut" },
    { d: "M4.01 9.09A8.5 8.5 0 0 1 18.51 6.54", accent: true },
    { d: "M19 4.5L18.8 6.65Q18.75 7.25 18.15 7.2L16 7", accent: true },
    { d: "M19.99 14.91A8.5 8.5 0 0 1 5.49 17.46", accent: true },
    { d: "M5 19.5L5.2 17.35Q5.25 16.75 5.85 16.8L8 17", accent: true },
  ],
});
