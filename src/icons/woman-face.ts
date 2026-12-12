import { createIcon } from "../core/createIcon";

export const WomanFaceIcon = /* @__PURE__ */ createIcon({
  name: "woman-face",
  category: "women",
  accent: "blink",
  nodes: [
    { d: "M4.5 20.5V11a7.5 7.5 0 0 1 15 0v9.5" },
    { d: "M12 7.5a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "solid" },
    { d: "M7.1 11.6c2.6.1 5.1-1.2 6.4-3.6", shape: "cut" },
    { d: "M10 13.5h.01", accent: true, shape: "cut" },
    { d: "M14 13.5h.01", accent: true, shape: "cut" },
    { d: "M10.5 15.75a2 2 0 0 0 3 0", shape: "cut" },
  ],
});
