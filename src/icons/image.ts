import { createIcon } from "../core/createIcon";

export const ImageIcon = /* @__PURE__ */ createIcon({
  name: "image",
  category: "media",
  accent: "lift",
  nodes: [
    { d: "M6.5 4.5H17.5a3 3 0 0 1 3 3V16.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V7.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M4 17L8.15 12.85Q9 12 9.9 12.79L12.1 14.71Q13 15.5 13.85 14.65L14.65 13.85Q15.5 13 16.4 13.8L20 17", shape: "cut" },
    { d: "M9 8a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "cut" },
  ],
});
