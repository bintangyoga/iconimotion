import { createIcon } from "../core/createIcon";

export const GiftCardIcon = /* @__PURE__ */ createIcon({
  name: "gift-card",
  category: "commerce",
  accent: "pop",
  nodes: [
    { d: "M5 5.5H19a2.5 2.5 0 0 1 2.5 2.5V16a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V8a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M8.5 5.5L8.5 18.5", shape: "cut" },
    { d: "M2.5 12L21.5 12", shape: "cut" },
    { d: "M8.5 12C7 9 4.5 9 4.5 10.5c0 .9 1.4 1.5 4 1.5Z", accent: true, shape: "cut" },
    { d: "M8.5 12c1.5-3 4-3 4-1.5 0 .9-1.4 1.5-4 1.5Z", accent: true, shape: "cut" },
  ],
});
