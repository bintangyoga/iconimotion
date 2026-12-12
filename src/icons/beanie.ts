import { createIcon } from "../core/createIcon";

export const BeanieIcon = /* @__PURE__ */ createIcon({
  name: "beanie",
  category: "clothing",
  accent: "bounce",
  nodes: [
    { d: "M5 14.5V11a7 7 0 0 1 14 0v3.5Z", shape: "solid" },
    { d: "M5.5 14.5H18.5a2 2 0 0 1 2 2V18a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V16.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M8 16.5L8 18", accent: true, shape: "cut" },
    { d: "M12 16.5L12 18", accent: true, shape: "cut" },
    { d: "M16 16.5L16 18", accent: true, shape: "cut" },
  ],
});
