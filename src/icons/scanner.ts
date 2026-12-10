import { createIcon } from "../core/createIcon";

export const ScannerIcon = /* @__PURE__ */ createIcon({
  name: "scanner",
  category: "devices",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 11.5H18.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V14a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4 8.5L19.5 4.25" },
    { d: "M17 15.5h.01", shape: "cut" },
    { d: "M6.5 15.5L12.5 15.5", accent: true, shape: "cut" },
  ],
});
