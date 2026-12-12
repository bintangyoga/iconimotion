import { createIcon } from "../core/createIcon";

export const MaternityCardIcon = /* @__PURE__ */ createIcon({
  name: "maternity-card",
  category: "pregnancy",
  accent: "lift",
  nodes: [
    { d: "M5.5 5H18.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7.75 8.25a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "cut" },
    { d: "M7.25 11.5h1a1 1 0 0 1 1 1c1.25.4 2 1.2 2 2.25 0 .3-.1.6-.25.75H6.25v-3a1 1 0 0 1 1-1Z", accent: true, shape: "cut" },
    { d: "M14 10L18.5 10", shape: "cut" },
    { d: "M14 14L17 14", shape: "cut" },
  ],
});
