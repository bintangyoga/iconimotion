import { createIcon } from "../core/createIcon";

export const ScannerIcon = /* @__PURE__ */ createIcon({
  name: "scanner",
  category: "devices",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 11H18.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V13.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4.5 8.75L19 5" },
    { d: "M6.5 15L17.5 15", accent: true, shape: "cut" },
  ],
});
