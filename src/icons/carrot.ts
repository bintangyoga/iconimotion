import { createIcon } from "../core/createIcon";

export const CarrotIcon = /* @__PURE__ */ createIcon({
  name: "carrot",
  category: "food",
  accent: "wiggle",
  nodes: [
    { d: "M4.6 19.4 12.3 8.5A2.3 2.3 0 0 1 15.5 11.7Z", shape: "solid" },
    { d: "M9.3 12.9L10.8 13.9", shape: "cut" },
    { d: "M7.2 15.9L8.4 16.7", shape: "cut" },
    { d: "M14.2 8L13.7 3.8", accent: true },
    { d: "M15.1 8.8L18.5 5.5", accent: true },
    { d: "M15.9 9.7L20.2 10.3", accent: true },
  ],
});
