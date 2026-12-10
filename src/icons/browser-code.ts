import { createIcon } from "../core/createIcon";

export const BrowserCodeIcon = /* @__PURE__ */ createIcon({
  name: "browser-code",
  category: "developer",
  accent: "pulse",
  nodes: [
    { d: "M6 4H18a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3 9L21 9", shape: "cut" },
    { d: "M6 6.5h.01", shape: "cut" },
    { d: "M8.75 6.5h.01", shape: "cut" },
    { d: "M10 12L8.94 13.33Q8 14.5 8.94 15.67L10 17", accent: true, shape: "cut" },
    { d: "M14 12L15.06 13.33Q16 14.5 15.06 15.67L14 17", accent: true, shape: "cut" },
  ],
});
