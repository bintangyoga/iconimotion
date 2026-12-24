import { createIcon } from "../core/createIcon";

export const KeyboardIcon = /* @__PURE__ */ createIcon({
  name: "keyboard",
  category: "devices",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 6H18.5a3 3 0 0 1 3 3V15a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V9a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M6.5 9.5h.01", shape: "cut" },
    { d: "M10 9.5h.01", shape: "cut" },
    { d: "M14 9.5h.01", shape: "cut" },
    { d: "M17.5 9.5h.01", shape: "cut" },
    { d: "M6.5 12.25h.01", shape: "cut" },
    { d: "M10 12.25h.01", shape: "cut" },
    { d: "M14 12.25h.01", shape: "cut" },
    { d: "M17.5 12.25h.01", shape: "cut" },
    { d: "M8 15L16 15", accent: true, shape: "cut" },
  ],
});
