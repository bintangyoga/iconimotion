import { createIcon } from "../core/createIcon";

export const SellerProfileIcon = /* @__PURE__ */ createIcon({
  name: "seller-profile",
  category: "marketplace",
  accent: "redraw",
  nodes: [
    { d: "M5.5 5H18.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M5.25 10.75L5.68 9.45Q6 8.5 7 8.5L9.5 8.5Q10.5 8.5 10.82 9.45L11.25 10.75", shape: "cut" },
    { d: "M5.25 10.75a1.5 1.5 0 0 0 3 0a1.5 1.5 0 0 0 3 0", shape: "cut" },
    { d: "M6 12.5L6 14.7Q6 15.5 6.8 15.5L9.7 15.5Q10.5 15.5 10.5 14.7L10.5 12.5", shape: "cut" },
    { d: "M14 10L18.5 10", accent: true, shape: "cut" },
    { d: "M14 14L17 14", accent: true, shape: "cut" },
  ],
});
